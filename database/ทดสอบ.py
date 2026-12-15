class Smartphone:
    # 1. ส่วนกำหนดคุณสมบัติเริ่มต้น (Constructor)
    def __init__(self, brand, model, storage_gb):
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb
        self.battery_percent = 100  # กำหนดค่าเริ่มต้นให้แบตเต็ม 100%
        self.is_screen_on = False   # เริ่มต้นหน้าจอปิดอยู่

    # 2. พฤติกรรมที่ 1: เปิด/ปิดหน้าจอ
    def toggle_screen(self):
        self.is_screen_on = not self.is_screen_on
        status = "เปิดหน้าจอ" if self.is_screen_on else "ล็อกหน้าจอ"
        print(f"{self.brand} {self.model}: {status}")

    # 3. พฤติกรรมที่ 2: โทรออก (เช็กแบตและลดแบต)
    def make_call(self, phone_number):
        if self.battery_percent > 0:
            self.battery_percent -= 2
            print(f"กำลังโทรหา {phone_number}... (แบตเหลือ {self.battery_percent}%)")
        else:
            print("แบตเตอรี่หมด ไม่สามารถโทรออกได้")

    # 4. พฤติกรรมที่ 3: ชาร์จแบต
    def charge_battery(self, amount):
        self.battery_percent = min(100, self.battery_percent + amount)
        print(f"ชาร์จแบตแล้ว ปัจจุบันแบตเตอรี่อยู่ที่ {self.battery_percent}%")


# --- ตัวอย่างการสั่งโรงงานผลิตมือถือออกมาใช้งาน (สร้าง Object) ---
# my_phone = Smartphone("Poco", "F7", 256)
# my_phone.toggle_screen()
# my_phone.make_call("081-234-5678")

class GamingPhone(Smartphone):  # <-- ใส่วงเล็บรับมรดกจาก Smartphone มาทั้งหมดเลย
    def turbo_boost(self):
        print("เปิดโหมดรีดเฟรมเรตสูงสุด!")
