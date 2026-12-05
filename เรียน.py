#แม่สุตรคูณ 
# number = int(input("ป้อนตัวเลขแม่สุตรคูณ: "))
# for i in range(1, 13):
    # print(number, "x", i, "=", number * i)


#หาผลรวมของตัวเลข 5 จำนวน
# total = 0
# for i in range(1, 6):
#     number = int(input("ป้อนตัวเลขที่ " + str(i) + ": "))  
#     total += number
# print("ผลรวมของตัวเลข 5 จำนวนคือ:", total)

#หาผลรวมของตัวเลข ไมจากำหนดจ
# total = 0
# while True:
#     number = int(input("ป้อนตัวเลข (0 เพื่อหยุด): "))
#     if number <= 0:
#         break
#     total += number
# print("ผลรวมของตัวเลขที่ป้อนเข้ามาคือ:", total)

# #Nested loop
# for i in range(11):
#     print("รอบที่", i,)
#     for j in range(6):
#         print("รอบที่", j)

#Nested loop ทดลองเอง

for i in range(1, 4):
    print("ครั้งที่", i,)
    username = input("ป้อนชื่อผู้ใช้: ")
    password = input("ป้อนรหัสผ่าน: ")
    if username == "jack0644" and password == "123555":
        print("Login successful")
        for j in range(6):
            print("รอบที่", j)
        break
else:
    print("Login failed") 
    