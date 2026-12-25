from employee import Employee

class Accounting(Employee):
    __departmentName = "แผนกบัญชี"
    def __init__(self,name,salary,age):
        super().__init__(name,salary,self.__departmentName)
        super().showdata()
        self.__age = age

    def __str__(self):
         return super().__str__() 

    def showdata(self):  
            print(f"อายุ = {self.__age}") 
            print(f"รายได้ต่อปี = {self._getincomm()}")
            print("------------------------------------")