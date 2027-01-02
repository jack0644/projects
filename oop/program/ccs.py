from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import mimetypes
import os
import socket
import threading
from tkinter import filedialog
import urllib.parse
import customtkinter as ctk
import pychromecast

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def _get_local_ip(target_host="8.8.8.8"):
    """หา IP ของเครื่องในวง LAN ที่ใช้เชื่อมต่อกับ Chromecast"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect((target_host, 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


class _SingleFileRangeHandler(BaseHTTPRequestHandler):
    """HTTP Handler ที่รองรับ Range requests (206 Partial Content) สำหรับ Chromecast"""

    protocol_version = "HTTP/1.1"
    disable_nagle_algorithm = True
    file_path = None

    def log_message(self, format, *args):
        pass

    def do_HEAD(self):
        self._serve(send_body=False)

    def do_GET(self):
        self._serve(send_body=True)

    def _serve(self, send_body=True):
        path = self.file_path
        if not path or not os.path.isfile(path):
            self.send_error(404, "File not found")
            return

        file_size = os.path.getsize(path)
        ctype, _ = mimetypes.guess_type(path)
        if not ctype:
            ctype = "video/mp4"

        range_header = self.headers.get("Range")
        start = 0
        end = file_size - 1
        status = 200

        if range_header and range_header.startswith("bytes="):
            byte_range = range_header.replace("bytes=", "", 1).split(",")[0].strip()
            parts = byte_range.split("-")
            if parts[0]:
                start = int(parts[0])
                if len(parts) > 1 and parts[1]:
                    end = min(int(parts[1]), file_size - 1)
            elif len(parts) > 1 and parts[1]:
                # รองรับ Range: bytes=-N (ท้ายไฟล์ เช่น อ่าน MP4 moov atom)
                start = max(0, file_size - int(parts[1]))
            if start > end or start >= file_size:
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{file_size}")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            status = 206

        length = end - start + 1
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(length))
        if status == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{file_size}")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.flush()

        if not send_body:
            return

        chunk_size = 1024 * 1024  # 1 MB ต่อรอบ เพื่อลด overhead การส่งข้อมูล
        try:
            self.connection.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, chunk_size)
            with open(path, "rb", buffering=chunk_size) as f:
                f.seek(start)
                remaining = length
                while remaining > 0:
                    data = f.read(min(chunk_size, remaining))
                    if not data:
                        break
                    self.connection.sendall(data)
                    remaining -= len(data)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
            pass


class ChromecastApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Chromecast Video Sender")
        self.geometry("540x380")
        self.resizable(False, False)

        self.chromecasts = []
        self.selected_cast = None
        self.browser = None
        self.http_server = None
        self.local_file_path = None

        # หัวข้อ
        self.label_title = ctk.CTkLabel(
            self, text="ส่งลิงก์และวิดีโอขึ้น Chromecast", font=("Segoe UI", 20, "bold")
        )
        self.label_title.pack(pady=(20, 10))

        # แถวเลือกอุปกรณ์ + ปุ่มสแกน
        self.device_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.device_frame.pack(fill="x", padx=30, pady=5)

        self.device_menu = ctk.CTkOptionMenu(
            self.device_frame, values=["กดสแกนเพื่อหาอุปกรณ์..."], width=310
        )
        self.device_menu.pack(side="left", padx=(0, 10))

        self.btn_scan = ctk.CTkButton(
            self.device_frame, text="สแกนหาทีวี", width=110, command=self.start_scan
        )
        self.btn_scan.pack(side="right")

        # ช่องวางลิงก์วิดีโอ + ปุ่มเลือกไฟล์ในเครื่อง
        self.url_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.url_frame.pack(fill="x", padx=30, pady=15)

        self.url_entry = ctk.CTkEntry(
            self.url_frame,
            placeholder_text="วางลิงก์ (.mp4/.m3u8) หรือกดเลือกไฟล์ในเครื่อง...",
            width=350,
            height=38,
        )
        self.url_entry.pack(side="left", padx=(0, 10))

        self.btn_browse = ctk.CTkButton(
            self.url_frame,
            text="เลือกไฟล์ในเครื่อง",
            width=120,
            height=38,
            command=self.browse_local_video,
        )
        self.btn_browse.pack(side="right")

        # ปุ่มส่งขึ้นจอ
        self.btn_cast = ctk.CTkButton(
            self,
            text="Cast ขึ้นทีวี",
            width=480,
            height=40,
            font=("Segoe UI", 14, "bold"),
            command=self.start_cast,
        )
        self.btn_cast.pack(pady=5)

        # แถวปุ่มควบคุม (Play / Pause / Stop)
        self.ctrl_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.ctrl_frame.pack(pady=10)

        ctk.CTkButton(self.ctrl_frame, text="เล่นต่อ", width=100, command=self.cmd_play).pack(side="left", padx=5)
        ctk.CTkButton(self.ctrl_frame, text="พักชั่วคราว", width=100, command=self.cmd_pause).pack(side="left", padx=5)
        ctk.CTkButton(self.ctrl_frame, text="หยุดเล่น", width=100, fg_color="#c0392b", hover_color="#e74c3c", command=self.cmd_stop).pack(side="left", padx=5)

        # สถานะด้านล่าง
        self.status_label = ctk.CTkLabel(
            self, text="สถานะ: พร้อมใช้งาน", text_color="#a0a0a0"
        )
        self.status_label.pack(pady=(15, 0))

        # เครดิตด้านล่างซ้ายมือ
        self.credit_label = ctk.CTkLabel(
            self,
            text="เวอร์ชั่น 0.1 | สร้างโดย jack0644",
            text_color="#707070",
            font=("Segoe UI", 11),
        )
        self.credit_label.pack(side="bottom", anchor="w", padx=15, pady=(0, 8))

        # ปิดการสแกนเมื่อปิดหน้าต่าง
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def set_status(self, text):
        self.after(0, lambda: self.status_label.configure(text=f"สถานะ: {text}"))

    def start_scan(self):
        self.btn_scan.configure(state="disabled", text="กำลังหา...")
        self.set_status("กำลังค้นหา Chromecast ในวง Wi-Fi...")
        threading.Thread(target=self._scan_worker, daemon=True).start()

    def _scan_worker(self):
        try:
            if self.browser:
                pychromecast.discovery.stop_discovery(self.browser)
            self.chromecasts, self.browser = pychromecast.get_chromecasts()

            if self.chromecasts:
                names = [f"{cc.name} ({cc.model_name})" for cc in self.chromecasts]
                self.after(0, lambda: self.device_menu.configure(values=names))
                self.after(0, lambda: self.device_menu.set(names[0]))
                self.set_status(f"พบอุปกรณ์ {len(names)} เครื่อง")
            else:
                self.after(0, lambda: self.device_menu.configure(values=["ไม่พบอุปกรณ์"]))
                self.after(0, lambda: self.device_menu.set("ไม่พบอุปกรณ์"))
                self.set_status("ไม่พบ Chromecast ในวง LAN เดียวกัน")
        except Exception as e:
            self.set_status(f"ผิดพลาด: {e}")
        finally:
            self.after(0, lambda: self.btn_scan.configure(state="normal", text="สแกนหาทีวี"))

    def _get_selected_cast(self):
        if not self.chromecasts:
            return None
        current = self.device_menu.get()
        for cc in self.chromecasts:
            if f"{cc.name} ({cc.model_name})" == current:
                return cc
        return self.chromecasts[0]

    def _stop_local_server(self):
        if self.http_server:
            try:
                self.http_server.shutdown()
                self.http_server.server_close()
            except Exception:
                pass
            self.http_server = None

    def browse_local_video(self):
        file_path = filedialog.askopenfilename(
            title="เลือกไฟล์วิดีโอหรือรูปภาพในเครื่อง",
            filetypes=[
                (
                    "Video & Image files",
                    "*.mp4 *.mkv *.webm *.mov *.m4v *.jpg *.jpeg *.png *.webp *.gif",
                ),
                ("Video files", "*.mp4 *.mkv *.webm *.mov *.m4v"),
                ("Image files", "*.jpg *.jpeg *.png *.webp *.gif"),
                ("All files", "*.*"),
            ],
        )
        if not file_path:
            return

        self.local_file_path = os.path.normpath(file_path)
        self._stop_local_server()

        handler = type(
            "_BoundFileHandler",
            (_SingleFileRangeHandler,),
            {"file_path": self.local_file_path},
        )
        self.http_server = ThreadingHTTPServer(("0.0.0.0", 0), handler)
        port = self.http_server.server_address[1]
        threading.Thread(target=self.http_server.serve_forever, daemon=True).start()

        cast = self._get_selected_cast()
        target_host = cast.cast_info.host if cast else "8.8.8.8"
        local_ip = _get_local_ip(target_host)
        safe_name = urllib.parse.quote(os.path.basename(self.local_file_path))
        local_url = f"http://{local_ip}:{port}/{safe_name}"

        self.url_entry.delete(0, "end")
        self.url_entry.insert(0, local_url)
        self.set_status(f"สร้างลิงก์จำลองแล้ว: {os.path.basename(self.local_file_path)}")

    def start_cast(self):
        url = self.url_entry.get().strip()
        if not url:
            self.set_status("กรุณาวางลิงก์วิดีโอก่อนครับ")
            return
        cast = self._get_selected_cast()
        if not cast:
            self.set_status("กรุณากดสแกนและเลือกทีวีก่อนครับ")
            return

        self.btn_cast.configure(state="disabled")
        self.set_status("กำลังเชื่อมต่อและส่งวิดีโอ...")
        threading.Thread(target=self._cast_worker, args=(cast, url), daemon=True).start()

    def _cast_worker(self, cast, url):
        try:
            cast.wait(timeout=10)
            self.selected_cast = cast
            mc = cast.media_controller
            lower_url = url.lower()
            if ".m3u8" in lower_url:
                content_type = "application/x-mpegurl"
            elif ".mkv" in lower_url:
                content_type = "video/x-matroska"
            else:
                guessed_type, _ = mimetypes.guess_type(lower_url.split("?")[0])
                content_type = guessed_type or "video/mp4"
            mc.play_media(url, content_type)
            mc.block_until_active(timeout=10)
            self.set_status(f"กำลังเล่นบน {cast.name}")
        except Exception as e:
            self.set_status(f"ส่งไม่สำเร็จ: {e}")
        finally:
            self.after(0, lambda: self.btn_cast.configure(state="normal"))

    def cmd_play(self):
        if self.selected_cast:
            self.selected_cast.media_controller.play()
            self.set_status("เล่นต่อ")

    def cmd_pause(self):
        if self.selected_cast:
            self.selected_cast.media_controller.pause()
            self.set_status("พักชั่วคราว")

    def cmd_stop(self):
        if self.selected_cast:
            self.selected_cast.media_controller.stop()
            self.set_status("หยุดเล่นแล้ว")

    def on_closing(self):
        self._stop_local_server()
        if self.browser:
            pychromecast.discovery.stop_discovery(self.browser)
        self.destroy()


if __name__ == "__main__":
    app = ChromecastApp()
    app.mainloop()
