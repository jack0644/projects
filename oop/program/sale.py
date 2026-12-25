from employee import Employee

class Sale(Employee):    
    __departmentName = "ฝ่ายขาย"
    def __init__(self,name,salary,area):
        super().__init__(name,salary,self.__departmentName)
        super().showdata()
        self.__area = area

    def showdata(self):  
            print(f"พื่้นที่ขาย = {self.__area}")   
            print("------------------------------------")