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

# class Employee:

#     def __init__(self,name,salary):
#         self._name = name
#         self.__salary = salary
#     def showdata(self):  
#         print(f"ชื่อพนักงาน = {self._name}")
#         print(f"เงินเดีอน = {self.__salary}")


# #สร้างวัตถุ
# obj1 = Employee("แจ็ค",1500)
# obj1.__salary = 5000
# obj1.showdata()

# obj2 = Employee("เจน",500)
# obj2.showdata()

# obj3 = Employee("น้อง",1000)
# obj3.showdata()

# print(isinstance(obj1,Employee))
# print(dir(obj1.__))

#Encapsuation)
#Access Modifier

#Setter, Getter Method
# class Employee:

#     def __init__(self,name,salary,department):
#         self.__name = name
#         self.__salary = salary
#         self.__department = department

#     def showdata(self):  
#         print(f"ชื่อพนักงาน = {self.__name}")
#         print(f"เงินเดีอน = {self.__salary}")
#         print(f"ตำแหน่ง = {self.__department}")

#     def setName(self,newname):
#         self.__name = newname

#     def setsalary(self,newsalary):
#         self.__salary = newsalary

#     def setdepartment(self,newdepartment):
#         self.__department = newdepartment    

#     def getName(self):
#         return self.__name
    
#     def getsalary(self):
#         return self.__salary 
         
#     def getdepartment(self):
#         return self.__department
    

class Employee:
    #class variable
    minsalary = 15000
    maxsalary = 30000
    company = "xyz"
    def __init__(self,name,salary,department):
        self.__name = name
        self.__salary = salary
        self.__department = department

    def showdata(self):  
        print(f"ชื่อพนักงาน = {self.__name}")
        print(f"เงินเดีอน = {self.__salary}")
        print(f"ตำแหน่ง = {self.__department}")

#การสืบทอดclass

class accounting(Employee):
    __departmentName = "แผนกบัญชี"
    def __init__(self):
        pass
        

class programmer(Employee):
    __departmentName = "แผกพัฒนาระบบ"
    def __init__(self):
        pass

class sale(Employee):    
    __departmentName = "ฝ่ายขาย"
    def __init__(self):
        pass


account = accounting()
programmer = programmer()
sale = sale()








#สร้างวัตถุ
# obj1 = Employee("แจ็ค",1500,"คนขับรถ")
# obj1.showdata()
# print(Employee._minsalary)
# print(Employee)


# obj1.setName("่jack0644") 
# obj1.setsalary(7000)
# obj1.setdepartment("it")
# obj1.showdata()

# print(f"ชื่อพนักงาน = {obj1.getName()}")
# print(f"เงินเดื่อน = {obj1.getsalary()}")
# print(f"ตำแหน่ง = {obj1.getdepartment()}")

# obj2 = Employee("เจน",500)
# obj2.showdata()

# obj3 = Employee("น้อง",1000)
# obj3.showdata()




