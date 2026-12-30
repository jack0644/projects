import threading
import customtkinter as ctk
from playwright.sync_api import sync_playwright

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BrowserControllerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Jack Browser Controller")
        self.geometry("620x500")

        # 1. ส่วนกรอก URL
        self.url_label = ctk.CTkLabel(self, text="กรอกลิงก์เว็บไซต์ที่ต้องการทดสอบ:")
        self.url_label.pack(pady=(15, 5))

        self.url_entry = ctk.CTkEntry(self, width=480, placeholder_text="https://example.com")
        self.url_entry.insert(0, "https://httpbin.org/get")
        self.url_entry.pack(pady=5)

        # 2. ส่วนเลือกเบราว์เซอร์ (เพิ่ม Edge และ Chrome)
        self.browser_label = ctk.CTkLabel(self, text="เลือกเบราว์เซอร์ที่จะเปิด:")
        self.browser_label.pack(pady=(10, 2))

        self.browser_choice = ctk.CTkOptionMenu(
            self,
            values=["Microsoft Edge", "Google Chrome", "Playwright Chromium"],
            width=220
        )
        self.browser_choice.set("Microsoft Edge")  # ตั้งค่าเริ่มต้นเป็น Edge
        self.browser_choice.pack(pady=5)

        # 3. ปุ่มสั่งเปิดเบราว์เซอร์
        self.start_btn = ctk.CTkButton(
            self,
            text="เปิดเบราว์เซอร์ & ดักดู Network",
            command=self.start_browser_thread
        )
        self.start_btn.pack(pady=15)

        # 4. กล่องแสดงผล Log
        self.log_box = ctk.CTkTextbox(self, width=540, height=230)
        self.log_box.pack(pady=10)
        self.log("พร้อมทำงาน... เลือกเบราว์เซอร์แล้วกดปุ่มด้านบนได้เลย")

    def log(self, message):
        """พิมพ์ข้อความลงกล่อง Log แบบปลอดภัยเมื่อเรียกจาก Thread อื่น"""
        self.after(0, self._append_log, message)

    def _append_log(self, message):
        self.log_box.insert("end", message + "\n")
        self.log_box.see("end")

    def reset_button(self):
        self.after(0, lambda: self.start_btn.configure(state="normal", text="เปิดเบราว์เซอร์ & ดักดู Network"))

    def start_browser_thread(self):
        url = self.url_entry.get().strip()
        selected_browser = self.browser_choice.get()

        # เช็กถ้าช่องว่าง ให้แจ้งเตือนแล้วหยุดทำงาน
        if not url:
            self.log("[!] กรุณากรอกลิงก์เว็บไซต์ก่อนครับ")
            return

        # ถ้าผู้ใช้ไม่ได้พิมพ์ http:// หรือ https:// นำหน้า ให้เติม https:// ให้อัตโนมัติ
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        self.start_btn.configure(state="disabled", text="กำลังทำงาน...")

        t = threading.Thread(
            target=self.run_playwright,
            args=(url, selected_browser),
            daemon=True
        )
        t.start()


    def run_playwright(self, target_url, selected_browser):
        self.log(f"[*] กำลังเปิด {selected_browser} ไปที่: {target_url}")

        try:
            with sync_playwright() as p:
                # เลือกวิธีเปิดตามเมนูที่ผู้ใช้เลือก
                if selected_browser == "Microsoft Edge":
                    browser = p.chromium.launch(channel="msedge", headless=False)
                elif selected_browser == "Google Chrome":
                    browser = p.chromium.launch(channel="chrome", headless=False)
                else:
                    browser = p.chromium.launch(headless=False)

                context = browser.new_context()
                page = context.new_page()

                def handle_request(request):
                    if request.resource_type in ["xhr", "fetch", "document"]:
                        self.log(f"[REQ] {request.method} -> {request.url[:70]}")

                page.on("request", handle_request)

                page.goto(target_url)
                self.log("[+] โหลดหน้าเว็บเสร็จสิ้น! ลองใช้งานในหน้าเว็บได้เลย")

                # รอจนกว่าผู้ใช้จะปิดหน้าต่างเบราว์เซอร์
                page.wait_for_event("close", timeout=0)

            self.log("[!] เบราว์เซอร์ถูกปิดแล้ว")

        except Exception as e:
            # ถ้ามี Error จะโชว์ในกล่อง Log ทันที ไม่เงียบหาย
            self.log(f"[ERROR] เกิดข้อผิดพลาด:\n{e}")

        finally:
            self.reset_button()


if __name__ == "__main__":
    app = BrowserControllerApp()
    app.mainloop()
