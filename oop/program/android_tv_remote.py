import asyncio
import os
import threading
import time
from androidtvremote2 import AndroidTVRemote, CannotConnect, ConnectionClosed, InvalidAuth
import customtkinter as ctk
from zeroconf import ServiceBrowser, ServiceListener, Zeroconf

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class _TVDiscoveryListener(ServiceListener):

  def __init__(self):
    self.devices = {}

  def add_service(self, zc, type_, name):
    info = zc.get_service_info(type_, name)
    if not info:
      return
    addrs = [a for a in info.parsed_addresses() if "." in a]
    if not addrs:
      return
    friendly_name = name.split(".")[0]
    self.devices[addrs[0]] = (friendly_name, addrs[0])

  def update_service(self, zc, type_, name):
    self.add_service(zc, type_, name)

  def remove_service(self, zc, type_, name):
    pass


class AndroidTVRemoteApp(ctk.CTk):

  def __init__(self):
    super().__init__()

    self.title("Android TV Remote v0.1")
    self.geometry("460x740")
    self.resizable(False, False)

    self.base_dir = os.path.dirname(os.path.abspath(__file__))
    self.certfile = os.path.join(self.base_dir, "atv_cert.pem")
    self.keyfile = os.path.join(self.base_dir, "atv_key.pem")

    self.remote = None
    self.connected = False
    self.found_devices = {}

    # สร้าง asyncio loop แยกไว้ใน background thread สำหรับ androidtvremote2
    self.loop = asyncio.new_event_loop()
    threading.Thread(target=self._run_loop, daemon=True).start()

    # 1. หัวข้อ
    ctk.CTkLabel(
        self,
        text="Android TV Remote & Keyboard",
        font=("Segoe UI", 20, "bold"),
    ).pack(pady=(16, 8))

    # 2. ส่วนสแกนหาทีวีในวง Wi-Fi (เหมือน Chromecast)
    self.scan_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.scan_frame.pack(fill="x", padx=25, pady=(4, 4))

    self.device_menu = ctk.CTkOptionMenu(
        self.scan_frame,
        values=["กดสแกนเพื่อหา Android TV..."],
        width=285,
        height=36,
        command=self.on_device_selected,
    )
    self.device_menu.pack(side="left", padx=(0, 8))

    self.btn_scan = ctk.CTkButton(
        self.scan_frame,
        text="สแกนหาทีวี",
        width=115,
        height=36,
        command=self.start_scan,
    )
    self.btn_scan.pack(side="right")

    # 3. ส่วนกรอก IP ของทีวี + ปุ่มเชื่อมต่อ
    self.conn_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.conn_frame.pack(fill="x", padx=25, pady=6)

    self.ip_entry = ctk.CTkEntry(
        self.conn_frame,
        placeholder_text="IP ของ Android TV (เช่น 192.168.1.50)",
        width=285,
        height=36,
    )
    self.ip_entry.pack(side="left", padx=(0, 8))

    self.btn_connect = ctk.CTkButton(
        self.conn_frame,
        text="เชื่อมต่อทีวี",
        width=115,
        height=36,
        command=self.start_connect,
    )
    self.btn_connect.pack(side="right")

    # 3. ช่องพิมพ์ข้อความจากคีย์บอร์ดส่งขึ้นทีวี
    self.text_frame = ctk.CTkFrame(self)
    self.text_frame.pack(fill="x", padx=25, pady=10)

    ctk.CTkLabel(
        self.text_frame, text="พิมพ์ข้อความส่งเข้าทีวี (กด Enter ได้):"
    ).pack(anchor="w", padx=12, pady=(8, 2))

    self.input_row = ctk.CTkFrame(self.text_frame, fg_color="transparent")
    self.input_row.pack(fill="x", padx=12, pady=(0, 10))

    self.text_entry = ctk.CTkEntry(
        self.input_row,
        placeholder_text="พิมพ์คำค้นหาหรือข้อความที่นี่...",
        width=290,
        height=36,
    )
    self.text_entry.pack(side="left", padx=(0, 8))
    self.text_entry.bind("<Return>", lambda _e: self.send_text_to_tv())

    ctk.CTkButton(
        self.input_row,
        text="ส่งข้อความ",
        width=90,
        height=36,
        command=self.send_text_to_tv,
    ).pack(side="right")

    # 4. ปุ่มควบคุมด้านบน (Power / Home / Back / Menu)
    self.top_ctrl = ctk.CTkFrame(self, fg_color="transparent")
    self.top_ctrl.pack(pady=(6, 4))

    ctk.CTkButton(
        self.top_ctrl,
        text="Power",
        width=85,
        fg_color="#c0392b",
        hover_color="#e74c3c",
        command=lambda: self.send_key("POWER"),
    ).pack(side="left", padx=4)
    ctk.CTkButton(
        self.top_ctrl,
        text="Home",
        width=85,
        command=lambda: self.send_key("HOME"),
    ).pack(side="left", padx=4)
    ctk.CTkButton(
        self.top_ctrl,
        text="Back",
        width=85,
        command=lambda: self.send_key("BACK"),
    ).pack(side="left", padx=4)
    ctk.CTkButton(
        self.top_ctrl,
        text="Menu",
        width=85,
        command=lambda: self.send_key("MENU"),
    ).pack(side="left", padx=4)

    # 5. แผงปุ่มทิศทาง (D-Pad)
    self.dpad_frame = ctk.CTkFrame(self)
    self.dpad_frame.pack(pady=10, padx=25)

    ctk.CTkButton(
        self.dpad_frame,
        text="▲",
        width=75,
        height=50,
        font=("Segoe UI", 18, "bold"),
        command=lambda: self.send_key("DPAD_UP"),
    ).grid(row=0, column=1, padx=6, pady=6)

    ctk.CTkButton(
        self.dpad_frame,
        text="◀",
        width=75,
        height=50,
        font=("Segoe UI", 18, "bold"),
        command=lambda: self.send_key("DPAD_LEFT"),
    ).grid(row=1, column=0, padx=6, pady=6)

    ctk.CTkButton(
        self.dpad_frame,
        text="OK",
        width=75,
        height=50,
        font=("Segoe UI", 16, "bold"),
        fg_color="#2980b9",
        command=lambda: self.send_key("DPAD_CENTER"),
    ).grid(row=1, column=1, padx=6, pady=6)

    ctk.CTkButton(
        self.dpad_frame,
        text="▶",
        width=75,
        height=50,
        font=("Segoe UI", 18, "bold"),
        command=lambda: self.send_key("DPAD_RIGHT"),
    ).grid(row=1, column=2, padx=6, pady=6)

    ctk.CTkButton(
        self.dpad_frame,
        text="▼",
        width=75,
        height=50,
        font=("Segoe UI", 18, "bold"),
        command=lambda: self.send_key("DPAD_DOWN"),
    ).grid(row=2, column=1, padx=6, pady=6)

    # 6. ปุ่มเสียง & เล่น/หยุด
    self.media_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.media_frame.pack(pady=8)

    ctk.CTkButton(
        self.media_frame,
        text="Vol -",
        width=85,
        command=lambda: self.send_key("VOLUME_DOWN"),
    ).pack(side="left", padx=4)
    ctk.CTkButton(
        self.media_frame,
        text="Mute",
        width=85,
        command=lambda: self.send_key("VOLUME_MUTE"),
    ).pack(side="left", padx=4)
    ctk.CTkButton(
        self.media_frame,
        text="Vol +",
        width=85,
        command=lambda: self.send_key("VOLUME_UP"),
    ).pack(side="left", padx=4)
    ctk.CTkButton(
        self.media_frame,
        text="Play/Pause",
        width=95,
        command=lambda: self.send_key("MEDIA_PLAY_PAUSE"),
    ).pack(side="left", padx=4)

    # 6.5 ปุ่มสั่งงานด้วยเสียง & ค้นหา (Assist / Search)
    self.voice_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.voice_frame.pack(pady=4)

    ctk.CTkButton(
        self.voice_frame,
        text="Voice / สั่งด้วยเสียง",
        width=180,
        fg_color="#16a085",
        hover_color="#1abc9c",
        command=lambda: self.send_key("ASSIST"),
    ).pack(side="left", padx=6)

    ctk.CTkButton(
        self.voice_frame,
        text="ค้นหา (Search)",
        width=160,
        command=lambda: self.send_key("SEARCH"),
    ).pack(side="left", padx=6)

    # 7. สถานะและเครดิตด้านล่าง
    self.status_label = ctk.CTkLabel(
        self, text="สถานะ: ยังไม่ได้เชื่อมต่อ", text_color="#a0a0a0"
    )
    self.status_label.pack(pady=(12, 4))

    self.credit_label = ctk.CTkLabel(
        self,
        text="เวอร์ชั่น 0.1 | สร้างโดย jack0644",
        text_color="#707070",
        font=("Segoe UI", 11),
    )
    self.credit_label.pack(side="bottom", anchor="w", padx=15, pady=(0, 8))

    # ผูกปุ่มลูกศรคีย์บอร์ดคอมพิวเตอร์ (ขึ้น/ลง/ซ้าย/ขวา/Enter/Esc) ให้คุมรีโมทได้
    for key_name in ("<Up>", "<Down>", "<Left>", "<Right>", "<Return>", "<Escape>"):
      self.bind(key_name, self._on_window_key)
    self.bind("<Button-1>", self._on_window_click)

    self.protocol("WM_DELETE_WINDOW", self.on_closing)

  def _run_loop(self):
    asyncio.set_event_loop(self.loop)
    self.loop.run_forever()

  def set_status(self, text):
    self.after(0, lambda: self.status_label.configure(text=f"สถานะ: {text}"))

  def start_scan(self):
    self.btn_scan.configure(state="disabled", text="กำลังหา...")
    self.set_status("กำลังสแกนหา Android TV ในวง Wi-Fi...")
    threading.Thread(target=self._scan_worker, daemon=True).start()

  def _scan_worker(self):
    zc = None
    try:
      zc = Zeroconf()
      listener = _TVDiscoveryListener()
      ServiceBrowser(zc, "_androidtvremote2._tcp.local.", listener)
      time.sleep(3.0)

      if listener.devices:
        self.found_devices = {
            f"{name} ({ip})": ip for name, ip in listener.devices.values()
        }
        labels = list(self.found_devices.keys())
        first_label = labels[0]
        self.after(0, lambda: self.device_menu.configure(values=labels))
        self.after(0, lambda: self.device_menu.set(first_label))
        self.after(0, lambda: self.on_device_selected(first_label))
        self.set_status(f"พบ Android TV {len(labels)} เครื่อง")
      else:
        self.found_devices = {}
        self.after(0, lambda: self.device_menu.configure(values=["ไม่พบอุปกรณ์"]))
        self.after(0, lambda: self.device_menu.set("ไม่พบอุปกรณ์"))
        self.set_status("ไม่พบ Android TV (ลองกรอก IP เองได้)")
    except Exception as e:
      self.set_status(f"สแกนผิดพลาด: {e}")
    finally:
      if zc:
        zc.close()
      self.after(0, lambda: self.btn_scan.configure(state="normal", text="สแกนหาทีวี"))

  def on_device_selected(self, choice):
    ip = self.found_devices.get(choice)
    if ip:
      self.ip_entry.delete(0, "end")
      self.ip_entry.insert(0, ip)

  def start_connect(self):
    host = self.ip_entry.get().strip()
    if not host:
      self.set_status("กรุณากรอก IP ของ Android TV ก่อนครับ")
      return

    self.btn_connect.configure(state="disabled", text="กำลังเชื่อมต่อ...")
    self.set_status(f"กำลังเชื่อมต่อ {host}...")
    asyncio.run_coroutine_threadsafe(self._connect_async(host), self.loop)

  async def _connect_async(self, host):
    try:
      if self.remote:
        self.remote.disconnect()

      self.remote = AndroidTVRemote(
          client_name="Jack0644 Remote",
          certfile=self.certfile,
          keyfile=self.keyfile,
          host=host,
          loop=self.loop,
          enable_ime=True,
          enable_voice=True,
      )

      if await self.remote.async_generate_cert_if_missing():
        await self._pair_device()

      try:
        await self.remote.async_connect()
      except InvalidAuth:
        await self._pair_device()
        await self.remote.async_connect()

      self.remote.keep_reconnecting()
      self.connected = True
      self.set_status(f"เชื่อมต่อกับ {host} สำเร็จแล้ว!")

    except (CannotConnect, ConnectionClosed) as e:
      self.connected = False
      self.set_status(f"เชื่อมต่อไม่ได้: {e}")
    except Exception as e:
      self.connected = False
      self.set_status(f"ผิดพลาด: {e}")
    finally:
      self.after(
          0, lambda: self.btn_connect.configure(state="normal", text="เชื่อมต่อทีวี")
      )

  async def _pair_device(self):
    self.set_status("กรุณาดูรหัส PIN 6 หลักบนหน้าจอทีวี...")
    await self.remote.async_start_pairing()

    # ขอรับรหัส PIN จากหน้าต่าง GUI อย่างปลอดภัยผ่าน main thread
    pin_future = asyncio.get_running_loop().create_future()

    def ask_pin():
      dialog = ctk.CTkInputDialog(
          text="กรอกรหัส PIN (Hex/6 หลัก) ที่ขึ้นบนหน้าจอทีวี:",
          title="จับคู่ Android TV",
      )
      pin = dialog.get_input()
      self.loop.call_soon_threadsafe(pin_future.set_result, pin)

    self.after(0, ask_pin)
    pin = await pin_future
    if not pin:
      raise InvalidAuth("ยกเลิกการใส่รหัส PIN")

    await self.remote.async_finish_pairing(pin.strip())

  def _is_typing_in_entry(self):
    focused = self.focus_get()
    return focused in (self.ip_entry._entry, self.text_entry._entry)

  def _on_window_click(self, event):
    if event.widget not in (self.ip_entry._entry, self.text_entry._entry):
      self.focus_set()

  def _on_window_key(self, event):
    if self._is_typing_in_entry():
      return
    key_map = {
        "Up": "DPAD_UP",
        "Down": "DPAD_DOWN",
        "Left": "DPAD_LEFT",
        "Right": "DPAD_RIGHT",
        "Return": "DPAD_CENTER",
        "Escape": "BACK",
    }
    key_code = key_map.get(event.keysym)
    if key_code:
      self.send_key(key_code)

  def send_key(self, key_code):
    self.focus_set()
    if not self.remote or not self.connected:
      self.set_status("กรุณาเชื่อมต่อทีวีก่อนกดปุ่มครับ")
      return
    self.loop.call_soon_threadsafe(self.remote.send_key_command, key_code)

  def send_text_to_tv(self):
    if not self.remote or not self.connected:
      self.set_status("กรุณาเชื่อมต่อทีวีก่อนส่งข้อความครับ")
      return
    text = self.text_entry.get()
    if not text:
      return
    self.loop.call_soon_threadsafe(self.remote.send_text, text)
    self.text_entry.delete(0, "end")
    self.set_status(f"ส่งข้อความแล้ว: {text}")

  def on_closing(self):
    if self.remote:
      try:
        self.loop.call_soon_threadsafe(self.remote.disconnect)
      except Exception:
        pass
    self.loop.call_soon_threadsafe(self.loop.stop)
    self.destroy()


if __name__ == "__main__":
  app = AndroidTVRemoteApp()
  app.mainloop()
