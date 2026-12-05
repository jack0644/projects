#โปรแกรมloing
is_login = False  
for i in range(1, 4):
    username = input("ป้อนชื่อผู้ใช้: ")
    password = input("ป้อนรหัสผ่าน: ") 

    if username == "jack" and password == "0644":
        print("เข้าสู่ระบบสำเร็จ")
        is_login = True
        break
    if 3 - i > 0:
        print(f"ข้อมูลไม่ถูกต้อง เหลือโอกาสอีก {3 - i} ครั้ง")
else:
    print("กรอกข้อมูลผิดครบ 3 ครั้ง กรุณาลองใหม่ภายหลัง")    
print(is_login)        