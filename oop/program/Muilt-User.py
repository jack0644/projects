import os
import re
import sys
import threading
import customtkinter as ctk
from playwright.sync_api import sync_playwright

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def _resource_path(filename):
  base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
  return os.path.join(base, filename)


def _app_dir():
  if getattr(sys, "frozen", False):
    return os.path.dirname(os.path.abspath(sys.executable))
  return os.path.dirname(os.path.abspath(__file__))


class MultiProfileBrowserApp(ctk.CTk):

  def __init__(self):
    super().__init__()

    self.title("Multi-User Browser Controller v0.1")
    self.geometry("660x600")

    icon_path = _resource_path("mis_icon.ico")
    if os.path.exists(icon_path):
      try:
        self.iconbitmap(icon_path)
      except Exception:
        pass

    # เก็บรายชื่อโปรไฟล์ที่กำลังเปิดอยู่ (ป้องกันเปิดโฟลเดอร์โปรไฟล์เดียวกันซ้อนกัน)
    self.active_profiles = set()

    # 1. ส่วนกรอก URL
    self.url_label = ctk.CTkLabel(self, text="กรอกลิงก์เว็บไซต์ที่ต้องการเปิด:")
    self.url_label.pack(pady=(15, 3))

    self.url_entry = ctk.CTkEntry(
        self, width=520, placeholder_text="www.google.com"
    )
    self.url_entry.insert(0, "www.google.com")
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

    # 3. ส่วนเปิดทีละ User (ตั้งชื่อโปรไฟล์เองได้)
    self.single_frame = ctk.CTkFrame(self)
    self.single_frame.pack(pady=(12, 6), padx=40, fill="x")

    ctk.CTkLabel(
        self.single_frame, text="ชื่อ User / โปรไฟล์:"
    ).pack(side="left", padx=(12, 8), pady=10)

    self.profile_entry = ctk.CTkEntry(
        self.single_frame, width=200, placeholder_text="เช่น User_1"
    )
    self.profile_entry.insert(0, "User_1")
    self.profile_entry.pack(side="left", padx=5, pady=10)

    self.open_one_btn = ctk.CTkButton(
        self.single_frame,
        text="เปิด User นี้",
        width=140,
        command=self.open_single_profile,
    )
    self.open_one_btn.pack(side="right", padx=12, pady=10)

    # 4. ส่วนเปิดหลาย User พร้อมกัน (User_1 .. User_N)
    self.batch_frame = ctk.CTkFrame(self)
    self.batch_frame.pack(pady=6, padx=40, fill="x")

    ctk.CTkLabel(
        self.batch_frame, text="เปิดหลาย User พร้อมกัน (จำนวน):"
    ).pack(side="left", padx=(12, 8), pady=10)

    self.count_entry = ctk.CTkEntry(self.batch_frame, width=80)
    self.count_entry.insert(0, "3")
    self.count_entry.pack(side="left", padx=5, pady=10)

    self.open_batch_btn = ctk.CTkButton(
        self.batch_frame,
        text="เปิดทั้งหมดพร้อมกัน",
        width=160,
        command=self.open_batch_profiles,
    )
    self.open_batch_btn.pack(side="right", padx=12, pady=10)

    # 5. กล่องแสดงผล Log
    self.log_box = ctk.CTkTextbox(self, width=580, height=240)
    self.log_box.pack(pady=12)
    self.log(
        "พร้อมทำงาน... แต่ละ User จะแยกโฟลเดอร์เก็บ Cookie/Session ออกจากกันอิสระ"
        " | Version 0.1 | Credit: jack0644"
    )

  def log(self, message):
    self.after(0, self._append_log, message)

  def _append_log(self, message):
    self.log_box.insert("end", message + "\n")
    self.log_box.see("end")

  def _get_valid_url(self):
    url = self.url_entry.get().strip()
    if not url:
      self.log("[!] กรุณากรอกลิงก์เว็บไซต์ก่อนครับ")
      return None
    if not url.startswith(("http://", "https://")):
      url = "https://" + url
    return url

  def _sanitize_name(self, name):
    # แปลงอักขระที่ไม่ปลอดภัยสำหรับชื่อโฟลเดอร์ให้เป็น _
    return re.sub(r"[^a-zA-Z0-9_\-ก-ฮะ-์]", "_", name.strip())

  def open_single_profile(self):
    url = self._get_valid_url()
    if not url:
      return

    raw_name = self.profile_entry.get()
    profile_name = self._sanitize_name(raw_name)
    if not profile_name:
      self.log("[!] กรุณาตั้งชื่อ User ก่อนครับ")
      return

    self._launch_profile_thread(url, self.browser_choice.get(), profile_name)

  def open_batch_profiles(self):
    url = self._get_valid_url()
    if not url:
      return

    try:
      count = int(self.count_entry.get().strip())
      if count < 1 or count > 20:
        raise ValueError
    except ValueError:
      self.log("[!] กรุณากรอกจำนวน User เป็นตัวเลข 1 - 20 ครับ")
      return

    selected_browser = self.browser_choice.get()
    for i in range(1, count + 1):
      self._launch_profile_thread(url, selected_browser, f"User_{i}")

  def _launch_profile_thread(self, url, selected_browser, profile_name):
    channel_map = {
        "Microsoft Edge": "msedge",
        "Google Chrome": "chrome",
    }
    channel = channel_map.get(selected_browser)
    browser_key = channel or "chromium"
    profile_key = f"{browser_key}:{profile_name}"

    if profile_key in self.active_profiles:
      self.log(f"[!] {profile_name} ({selected_browser}) กำลังเปิดอยู่แล้ว")
      return

    self.active_profiles.add(profile_key)

    t = threading.Thread(
        target=self.run_profile_browser,
        args=(url, selected_browser, channel, browser_key, profile_name, profile_key),
        daemon=True,
    )
    t.start()

  def run_profile_browser(
      self, target_url, selected_browser, channel, browser_key, profile_name, profile_key
  ):
    base_dir = _app_dir()
    user_data_dir = os.path.join(base_dir, "profiles", browser_key, profile_name)

    self.log(f"[*] กำลังเปิด {profile_name} ({selected_browser}) -> {target_url}")

    try:
      # แต่ละ Thread ต้องสร้าง sync_playwright() แยกของตัวเอง
      with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir,
            channel=channel,
            headless=False,
            chromium_sandbox=True,
        )
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(target_url)
        self.log(f"[+] {profile_name} พร้อมใช้งาน (เก็บข้อมูลแยกที่: profiles/{browser_key}/{profile_name})")

        # รอจนกว่าผู้ใช้จะปิดหน้าต่างของ User นี้
        context.wait_for_event("close", timeout=0)

      self.log(f"[-] ปิดหน้าต่าง {profile_name} แล้ว")

    except Exception as e:
      self.log(f"[ERROR] {profile_name}: {e}")

    finally:
      self.after(0, lambda: self.active_profiles.discard(profile_key))


if __name__ == "__main__":
  app = MultiProfileBrowserApp()
  app.mainloop()
