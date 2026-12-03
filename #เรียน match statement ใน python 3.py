#เรียน match statement ใน python 3.10
service = input("ป้อนหมายเลขบริการ(1-3) : ")

match service:
    case "1":print("คุณเลือกบริการ 1")
    case "2":print("คุณเลือกบริการ 2")
    case "3":print("คุณเลือกบริการ 3")
    case _:print("หมายเลขบริการไม่ถูกต้อง")