#โปแกรมจัดการข้อมูล

# class Employee:
#     def detail(self,name,salary):
#         self.name = name
#         self.salary = salary
#         print(f"ชื่อพนักงาน = {self.name}")
#         print(f"เงินเดีอน = {self.salary}")


# #สร้างวัตถุ
# obj1 = Employee()
# obj1.detail("แจ็ค",1500)

# obj2 = Employee()
# obj2.detail("เจน",500)

# obj3 = Employee()
# obj3.detail("น้อง",800)

#สร้าง constructor

class Employee:

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def showdata(self):  
        print(f"ชื่อพนักงาน = {self.name}")
        print(f"เงินเดีอน = {self.salary}")


#สร้างวัตถุ
obj1 = Employee("แจ็ค",1500)
obj1.showdata()

obj2 = Employee("เจน",500)
obj2.showdata()

obj3 = Employee("น้อง",1000)
obj3.showdata()
