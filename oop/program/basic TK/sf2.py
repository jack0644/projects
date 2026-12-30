import os
import threading
from tkinter import filedialog
import customtkinter as ctk
from playwright.sync_api import sync_playwright

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BrowserControllerApp(ctk.CTk):

  def __init__(self):
    super().__init__()

    self.title("Jack Browser Controller")
    self.geometry("640x580")

    # เก็บ Path ของโฟลเดอร์ Extension ที่เลือก
    self.extension_path = ""

    # 1. ส่วนกรอก URL
    self.url_label = ctk.CTkLabel(self, text="กรอกลิงก์เว็บไซต์ที่ต้องการทดสอบ:")
    self.url_label.pack(pady=(15, 3))

    self.url_entry = ctk.CTkEntry(
        self, width=500, placeholder_text="www.example.com"
    )
    self.url_entry.insert(0, "https://httpbin.org/get")
    self.url_entry.pack(pady=5)

    # 2. ส่วนเลือกเบราว์เซอร์
    self.browser_label = ctk.CTkLabel(self, text="เลือกเบราว์เซอร์ที่จะเปิด:")
    self.browser_label.pack(pady=(10, 2))

    self.browser_choice = ctk.CTkOptionMenu(
        self,
        values=["Microsoft Edge", "Google Chrome", "Playwright Chromium"],
        width=220,
    )
    self.browser_choice.set("Microsoft Edge")
    self.browser_choice.pack(pady=5)

    # 3. ส่วนเลือกโฟลเดอร์ Extension
    self.ext_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.ext_frame.pack(pady=(10, 5), fill="x", padx=70)

    self.ext_entry = ctk.CTkEntry(
        self.ext_frame,
        width=360,
        placeholder_text="ยังไม่ได้เลือก Extension (ถ้ามีให้กดปุ่มขวา)",
    )
    self.ext_entry.pack(side="left", padx=(0, 8))

    self.ext_btn = ctk.CTkButton(
        self.ext_frame,
        text="เลือก Extension",
        width=120,
        command=self.browse_extension,
    )
    self.ext_btn.pack(side="left")

    # 4. ปุ่มสั่งเปิดเบราว์เซอร์
    self.start_btn = ctk.CTkButton(
        self,
        text="เปิดเบราว์เซอร์",
        command=self.start_browser_thread,
        height=38,
    )
    self.start_btn.pack(pady=15)

    # 5. กล่องแสดงผล Log
    self.log_box = ctk.CTkTextbox(self, width=560, height=220)
    self.log_box.pack(pady=5)
    self.log("พร้อมทำงาน... เลือกเบราว์เซอร์และ Extension (ถ้ามี) แล้วกดปุ่มได้เลย")

  def browse_extension(self):
    """เปิดหน้าต่างให้เลือกโฟลเดอร์ Extension (ที่มีไฟล์ manifest.json)"""
    folder = filedialog.askdirectory(
        title="เลือกโฟลเดอร์ Extension (ที่มีไฟล์ manifest.json)"
    )
    if folder:
      self.extension_path = os.path.normpath(folder)
      self.ext_entry.delete(0, "end")
      self.ext_entry.insert(0, self.extension_path)

      manifest_file = os.path.join(self.extension_path, "manifest.json")
      if os.path.exists(manifest_file):
        self.log(f"[+] เลือก Extension แล้ว: {self.extension_path}")
      else:
        self.log("[!] คำเตือน: ไม่พบไฟล์ manifest.json ในโฟลเดอร์ที่เลือก")

  def log(self, message):
    self.after(0, self._append_log, message)

  def _append_log(self, message):
    self.log_box.insert("end", message + "\n")
    self.log_box.see("end")

  def reset_button(self):
    self.after(
        0,
        lambda: self.start_btn.configure(
            state="normal", text="เปิดเบราว์เซอร์"
        ),
    )

  def start_browser_thread(self):
    url = self.url_entry.get().strip()
    selected_browser = self.browser_choice.get()
    ext_dir = self.ext_entry.get().strip()

    if not url:
      self.log("[!] กรุณากรอกลิงก์เว็บไซต์ก่อนครับ")
      return

    if not url.startswith(("http://", "https://")):
      url = "https://" + url

    self.start_btn.configure(state="disabled", text="กำลังทำงาน...")

    t = threading.Thread(
        target=self.run_playwright,
        args=(url, selected_browser, ext_dir),
        daemon=True,
    )
    t.start()

  def run_playwright(self, target_url, selected_browser, ext_dir):
    self.log(f"[*] กำลังเปิด {selected_browser} ไปที่: {target_url}")

    channel_map = {
        "Microsoft Edge": "msedge",
        "Google Chrome": "chrome",
    }
    channel = channel_map.get(selected_browser)
    profile_name = channel or "chromium"

    # แยกโฟลเดอร์เก็บโปรไฟล์ตามแต่ละเบราว์เซอร์ เพื่อไม่ให้ข้อมูลโปรไฟล์ชนกัน
    user_data_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "browser_profile",
        profile_name,
    )

    # เตรียม Arguments สำหรับโหลด Extension
    launch_args = []
    if ext_dir:
      if os.path.isdir(ext_dir):
        if selected_browser == "Google Chrome":
          self.log(
              "[!] หมายเหตุ: Google Chrome เวอร์ชันใหม่ (137+) บล็อกการโหลด"
              " Extension ผ่าน --load-extension หาก Extension ไม่ทำงาน"
              " แนะนำให้เปลี่ยนไปใช้ Playwright Chromium แทนครับ"
          )
        launch_args.extend([
            f"--disable-extensions-except={ext_dir}",
            f"--load-extension={ext_dir}",
        ])
        self.log(f"[*] กำลังโหลด Extension จาก: {ext_dir}")
      else:
        self.log(f"[!] ไม่พบโฟลเดอร์ Extension: {ext_dir} (เปิดแบบไม่ใส่ Extension)")

    try:
      with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir,
            channel=channel,
            headless=False,
            chromium_sandbox=True,
            args=launch_args or None,
            ignore_default_args=["--disable-extensions"]
            if launch_args
            else None,
        )

        page = context.pages[0] if context.pages else context.new_page()
        page.goto(target_url)
        self.log("[+] โหลดหน้าเว็บเสร็จสิ้น! ลองใช้งานในหน้าเว็บได้เลย")

        # รอจนกว่าผู้ใช้จะปิดหน้าต่างเบราว์เซอร์
        context.wait_for_event("close", timeout=0)

      self.log("[!] เบราว์เซอร์ถูกปิดแล้ว")

    except Exception as e:
      self.log(f"[ERROR] เกิดข้อผิดพลาด:\n{e}")

    finally:
      self.reset_button()


if __name__ == "__main__":
  app = BrowserControllerApp()
  app.mainloop()