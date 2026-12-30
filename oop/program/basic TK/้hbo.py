import os
import shutil
import threading
from tkinter import filedialog
import customtkinter as ctk
import yt_dlp

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class VideoDownloaderApp(ctk.CTk):

  def __init__(self):
    super().__init__()

    self.title("Video Downloader (yt-dlp)")
    self.geometry("640x560")

    self.output_dir = os.path.join(os.path.expanduser("~"), "Downloads")
    if not os.path.isdir(self.output_dir):
      self.output_dir = os.path.dirname(os.path.abspath(__file__))

    # 1. ส่วนกรอก URL
    self.url_label = ctk.CTkLabel(
        self, text="กรอกลิงก์วิดีโอที่ต้องการดาวน์โหลด (รองรับเว็บทั่วไปที่ไม่มี DRM):"
    )
    self.url_label.pack(pady=(15, 3))

    self.url_entry = ctk.CTkEntry(
        self, width=520, placeholder_text="https://..."
    )
    self.url_entry.pack(pady=5)

    # 2. ส่วนเลือกโฟลเดอร์ปลายทาง
    self.dir_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.dir_frame.pack(pady=(10, 5), fill="x", padx=60)

    self.dir_entry = ctk.CTkEntry(self.dir_frame, width=380)
    self.dir_entry.insert(0, self.output_dir)
    self.dir_entry.pack(side="left", padx=(0, 8))

    self.dir_btn = ctk.CTkButton(
        self.dir_frame,
        text="เลือกโฟลเดอร์",
        width=120,
        command=self.browse_output_dir,
    )
    self.dir_btn.pack(side="left")

    # 3. ส่วนเลือกความละเอียด / รูปแบบไฟล์
    self.format_label = ctk.CTkLabel(self, text="เลือกรูปแบบ / ความละเอียด:")
    self.format_label.pack(pady=(10, 2))

    self.format_choice = ctk.CTkOptionMenu(
        self,
        values=[
            "Best Video + Audio",
            "1080p",
            "720p",
            "Audio Only (Best)",
        ],
        width=220,
    )
    self.format_choice.set("Best Video + Audio")
    self.format_choice.pack(pady=5)

    # 4. ปุ่มเริ่มดาวน์โหลด
    self.download_btn = ctk.CTkButton(
        self,
        text="เริ่มดาวน์โหลด",
        command=self.start_download_thread,
        height=38,
    )
    self.download_btn.pack(pady=12)

    # 5. แถบความคืบหน้าและกล่อง Log
    self.progress_bar = ctk.CTkProgressBar(self, width=520)
    self.progress_bar.set(0)
    self.progress_bar.pack(pady=(0, 10))

    self.log_box = ctk.CTkTextbox(self, width=560, height=200)
    self.log_box.pack(pady=5)
    self.log("พร้อมทำงาน... วางลิงก์วิดีโอแล้วกด 'เริ่มดาวน์โหลด' ได้เลย")

  def browse_output_dir(self):
    folder = filedialog.askdirectory(title="เลือกโฟลเดอร์สำหรับบันทึกไฟล์")
    if folder:
      self.output_dir = os.path.normpath(folder)
      self.dir_entry.delete(0, "end")
      self.dir_entry.insert(0, self.output_dir)

  def log(self, message):
    self.after(0, self._append_log, message)

  def _append_log(self, message):
    self.log_box.insert("end", message + "\n")
    self.log_box.see("end")

  def set_progress(self, value):
    self.after(0, self.progress_bar.set, value)

  def reset_button(self):
    self.after(
        0,
        lambda: self.download_btn.configure(
            state="normal", text="เริ่มดาวน์โหลด"
        ),
    )

  def start_download_thread(self):
    url = self.url_entry.get().strip()
    save_dir = self.dir_entry.get().strip()
    selected_format = self.format_choice.get()

    if not url:
      self.log("[!] กรุณากรอกลิงก์วิดีโอก่อนครับ")
      return

    if not save_dir or not os.path.isdir(save_dir):
      self.log("[!] ไม่พบโฟลเดอร์ปลายทาง กรุณาเลือกโฟลเดอร์ใหม่")
      return

    self.download_btn.configure(state="disabled", text="กำลังดาวน์โหลด...")
    self.set_progress(0)

    t = threading.Thread(
        target=self.run_yt_dlp,
        args=(url, save_dir, selected_format),
        daemon=True,
    )
    t.start()

  def _progress_hook(self, d):
    status = d.get("status")
    if status == "downloading":
      total = d.get("total_bytes") or d.get("total_bytes_estimate")
      downloaded = d.get("downloaded_bytes", 0)
      if total and total > 0:
        self.set_progress(downloaded / total)
    elif status == "finished":
      self.set_progress(1.0)
      filename = os.path.basename(d.get("filename", ""))
      self.log(f"[+] ดาวน์โหลดไฟล์เสร็จสิ้น: {filename}")

  def run_yt_dlp(self, url, save_dir, selected_format):
    has_ffmpeg = shutil.which("ffmpeg") is not None

    if has_ffmpeg:
      format_map = {
          "Best Video + Audio": "bv*+ba/b",
          "1080p": "bv*[height<=1080]+ba/b[height<=1080]",
          "720p": "bv*[height<=720]+ba/b[height<=720]",
          "Audio Only (Best)": "ba/b",
      }
    else:
      self.log(
          "[!] ไม่พบ ffmpeg ในเครื่อง: เปลี่ยนไปใช้รูปแบบไฟล์เดี่ยว"
          " (ไม่ต้องรวมภาพ/เสียง)"
      )
      format_map = {
          "Best Video + Audio": "b[ext=mp4]/b",
          "1080p": "b[height<=1080][ext=mp4]/b[height<=1080]/b",
          "720p": "b[height<=720][ext=mp4]/b[height<=720]/b",
          "Audio Only (Best)": "ba/b",
      }

    class _Logger:

      def __init__(self, log_fn):
        self._log = log_fn

      def debug(self, msg):
        pass

      def warning(self, msg):
        self._log(f"[WARN] {msg}")

      def error(self, msg):
        self._log(f"[ERROR] {msg}")

    ydl_opts = {
        "format": format_map.get(selected_format, "b[ext=mp4]/b"),
        "outtmpl": os.path.join(save_dir, "%(title)s.%(ext)s"),
        "progress_hooks": [self._progress_hook],
        "logger": _Logger(self.log),
        "noplaylist": True,
    }

    self.log(f"[*] เริ่มดึงข้อมูลจาก: {url}")
    try:
      with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
      self.log("[+] เสร็จสมบูรณ์!")
    except Exception as e:
      self.log(f"[ERROR] เกิดข้อผิดพลาด:\n{e}")
    finally:
      self.reset_button()


if __name__ == "__main__":
  app = VideoDownloaderApp()
  app.mainloop()
