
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
    def __init__(self,name,salary):
        super().__init__(name,salary,self.__departmentName)
        self.showdata()

class programmer(Employee):
    __departmentName = "แผกพัฒนาระบบ"
    def __init__(self,name,salary):
        super().__init__(name,salary,self.__departmentName)
        self.showdata()

class sale(Employee):    
    __departmentName = "ฝ่ายขาย"
    def __init__(self,name,salary):
        super().__init__(name,salary,self.__departmentName)
        self.showdata()

account = accounting("แจ็ค",12000)
programmer = programmer("jack",15000)
sale = sale("kafiw",12500)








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




