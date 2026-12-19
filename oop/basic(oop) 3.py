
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

#รายได้ต่อปี
    def _getincomm(self):
        return self.__salary *12

    def __str__(self):
        return (f"ชื่อพนักงาน = {self.__name} , เงินเดือน = {self.__salary} , ตำแหน่ง = {self.__department} , รายได้ต่อปี = {self.__salary *12}")

#การสืบทอดclass

class Accounting(Employee):
    __departmentName = "แผนกบัญชี"
    def __init__(self,name,salary):
        super().__init__(name,salary,self.__departmentName)
        

class Programmer(Employee):
    __departmentName = "แผนกพัฒนาระบบ"
    def __init__(self,name,salary):
        super().__init__(name,salary,self.__departmentName)
        

class Sale(Employee):    
    __departmentName = "ฝ่ายขาย"
    def __init__(self,name,salary):
        super().__init__(name,salary,self.__departmentName)
        
# เรียกใช้งาน
account = Accounting("แจ็ค",10000)
print(account)

programmer = Programmer("jack",15000)
print(programmer)

sale = Sale("kafiw",12500)
print(sale)








