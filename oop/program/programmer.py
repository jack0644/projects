from employee import Employee

class Programmer(Employee):
    __departmentName = "แผนกพัฒนาระบบ"
    def __init__(self,name,salary,exe,skill):
        super().__init__(name,salary,self.__departmentName)
        super().showdata()
        self.__skill = skill  
        self.__exe = exe

    def showdata(self):  
            print(f"ประสบการ = {self.__exe} ปี")   
            print(f"ความสามารถ = {self.__skill}")
            print("------------------------------------")