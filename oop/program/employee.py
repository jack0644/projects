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

    def _getincomm(self,bonus = 0):

            return (self.__salary *12) + bonus

    def __str__(self):
        return (f"ชื่อพนักงาน = {self.__name} , เงินเดือน = {self.__salary} , ตำแหน่ง = {self.__department} , รายได้ต่อปี = {self.__salary *12}")
