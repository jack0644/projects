#เรียน nested - if
username = input("กรุณากรอกชื่อของคุณ: ")
password = input("กรุณากรอกรหัสผ่านของคุณ: ")

if username == "jack" and password == "1234":
    print("เข้าสู่ระบบสำเร็จ")
    print("ยินดีต้อนรับ", username)
    server = input("กรุณากรอกชื่อเซิร์ฟเวอร์ที่ต้องการเชื่อมต่อ(1-2): ")
    if server == "1":
        print("คุณได้เชื่อมต่อเซิร์ฟเวอร์ 1")
    elif server == "2":
        print("คุณได้เชื่อมต่อเซิร์ฟเวอร์ 2")
    else:
        print("ชื่อเซิร์ฟเวอร์ไม่ถูกต้อง")

else:
    print("ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")
    print("กรุณาลองใหม่")

