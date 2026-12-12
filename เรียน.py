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

# for i in range(1, 4):
#     print("ครั้งที่", i,)
#     username = input("ป้อนชื่อผู้ใช้: ")
#     password = input("ป้อนรหัสผ่าน: ")
#     if username == "jack0644" and password == "123555":
#         print("Login successful")
#         for j in range(6):
#             print("รอบที่", j)
#         break
# else:
#     print("Login failed") 
    
# jack = "jack0644"
# print(jack[:3+1])
  

#ฟังชั่จัดการ string
# name = "Jack0644"
#print(name.upper())
#print(name.lower())
# print(name.startswith("Jack"))

# name = input("ป้อนชื่อผู้ใช้: ")

# if name.startswith("นาย"):
#     print("คุณเป็นผู้ชาย")
# elif name.startswith("นาง"):
#     print("คุณเป็นผู้หญิง")    

# month = input("ป้อนเดือน: ")
# if month.endswith("คม"):
#     print("เดือนนี้มี 31 วัน")
# elif month.endswith("ยน"):
#     print("เดือนนี้มี 30 วัน")    

# text= "Hello World!"
# #print(text.find("World"))  # Output: 6
# print(text.count("l"))  # Output: 3
# text = ""


# List
# products = ["apple", "banana", "orange", "grape"]
# print(len(products))  # Output: 
# print(products[0])  # Output: apple
# print(products[-1])  # Output: grape
# print(products[1:3])  # Output: ['banana', 'orange']
# for product in products:
#     print(product)

# colors1 = ["แดง", "เขียว", "น้ำเงิน", "เหลือง"]
# colors2 = list(("ม่วง", "ส้ม", "ชมพู"))

# fullcolors = colors1 + colors2
# print(fullcolors)  # Output: ['แดง', 'เขียว', 'น้ำเงิน', 'เหลือง', 'ม่วง', 'ส้ม', 'ชมพู']
# colors1 = ["แดง", "เขียว", "น้ำเงิน", "เหลือง"]
# print(colors1[2])

#จัดการฟังชันกับ list
# colors1 = ["แดง", "เขียว", "น้ำเงิน", "เหลือง"]
# #colors1.append("ม่วง")
# #colors1.extend(["ส้ม", "ชมพู"])
# # colors1.insert(2, "ฟ้า")
# # colors1.insert(3, "แดง")
# # #print(colors1.count("แดง"))  # Output: 2
# # print(colors1)
# colors1.sort()
# print(colors1)  # Output: ['แดง', 'เขียว', 'น้ำเงิน', 'เหลือง', 'ส้ม', 'ชมพู']

# #tuple
# my_tuple = (1, 2, 3, 4, 5)
# print(my_tuple)

#set
#my_set = {1, 2, 3, 4, 5}
# animals = {"cat", "dog", "bird", "fish"}
# for item in animals:
#     print(item)

#dictionary
# my_dict = {
#     "name": "Jack",
#     "age": 31,
#     "city": "pisanulok"
# }
# for key, value in my_dict.items():
#     print(key, ":", value)

# colors = {
#     "red": "แดง",
#     "green": "เขียว",
#     "blue": "น้ำเงิน"
# }
# print(colors["red"])  # Output: แดง
# print(colors.keys())  # Output: dict_keys(['red', 'green', 'blue'])
# print(colors.values())  # Output: dict_values(['แดง', 'เขียว', 'น้ำเงิน'])

# for key, value in colors.items():
#     print(key, ":", value)  # Output: red: แดง, green: เขียว, blue: น้ำเงิน

#identity operator
# color1 = ["แดง", "เขียว", "น้ำเงิน"]
# color2 = ["แดง", "เขียว", "น้ำเงิน"]
# data = color1
# print(color1 is data)  # Output: True
# print(color1 is  color2)  # Output: False
# print(color1 is not data)  # Output: False
# print(color1 is not  color2)  # Output: True
# print(color1)

#ฟังก์ชั่น (FUNction)

# def sayhello(username,age):
#     print('สวัสดีครับ',username)
#     print("ปีนี้คุณมีอายุ",age,'ปี')

# def showTable(num):
#     print(f"_____แม่ {num}_______")
#     for i in range(1,13):
#         print(f"{num} x {i} = {num*i}")

# #เรียกใช้
# sayhello("แจ็ค",31)
# sayhello("jack0644",30)
# showTable (int(input("ป้อนแม่สูตรคูณ")))   


# # #ฟังก์ขันแบบมีพารามิเตอร์
# #ข้อมลูแบบลำดับ *args
# #ข้อมลูแบบกำหนดชื่อ **kwargs
# def saveEmployee(*args): #tuple
#     print(f"ชื่อพนักงาน {args[0]} ,แผนก {args[1]}")
#     print(f"เงินเดือน {args[2]} บาท")
#     print(f"ที่อยู่ {args[3]}")
#     print("--------------")


# #เรียกใช้
# saveEmployee("jack" , "it",500,"32/1")

#ฟังก์ชั่นแบบมีค่าส่งกลับ

# def getcapital():
#     return "พิษณุโลก"

# mydata = getcapital()
# print("เมืองหลวงของฉัน ",mydata)

#ฟังก์ชั่นแบบรับและส่งค่า

# def checkNumber(number):
#     if number % 2 == 0:
#         return "เลขคู่"
#     else:
#         return "เลขคี่"

# def summation(*data):
#     total=0
#     for item in data:
#         total+=item
#     return total
# print(summation(15,20))
# print(summation(10,20,30))    


# # result = checkNumber(10)    
# # print("ผลลัพธ์ = ",result)

#lambda
# def power(base,n):
#     return base**n
# result = power(2,3)
# print("ผลลัพธ์ = ",result)


# result = lambda base,n : base**n
# print("ผลลัพธ์ = ",result(2,3))

#ขอบเขตตัวแปร

# balance=1000

# def displaybalance():
#     print("ยอดเงินคงเหลือในบัญชี ",balance,"บาท")

# def deposit(value):
#     global balance
#     money=value
#     if(money<=0):
#         print("ไม่สามารถฝากเงินได้")
#         return
#     print("ฝากเงินจำนวน",money, "บาท")
#     balance+=money


# def withdraw(valua):
#     global balance    
#     amount=valua
#     if amount<=0 or amount>balance:
#         print('ไม่สามารถถอนเงินได้')
#         return
    
#     print("ถอนเงิน ",amount, "บาท") 
#     balance-=amount   


# displaybalance()
# deposit(int(input ("ใส่ยอดเงินที่ต้องการฝาก")))
# withdraw(int(input("ใส่ยอดเงินที่ต้องการถอน")))
# displaybalance()

#Exception
# number1 = int(input("ป้อนตัวเลขที่ 1:"))
# number2 = int(input("ป้อนตัวเลขที่ 2:"))

# result = number1/number2
# print("ผลลัพธ์ =",result)

# try:
#     number1 = int(input("ป้อนตัวเลขที่ 1:"))
#     number2 = int(input("ป้อนตัวเลขที่ 2:"))
#     if number1 <0 or number2 <0:
#         raise Exception("ข้อมูลตัวเลขต้องเป็นค่าบวกเท่านั้น!")

#     result = number1/number2
#     print("ผลลัพธ์ =",result)
# except ValueError:
#     print("ข้อมูลไม่ถูกต้อง กรุณาป้อนข้อมูลเฉพาะตัวเลขเท่านั้น!")    
# except ZeroDivisionError:
#     print("หารด้วย0ไม่ได้!")
# finally:
#     print("------------------")
#     print("end program")
#     print("------------------")
