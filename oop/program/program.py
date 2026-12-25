from employee import Employee
from account import Accounting
from programmer import Programmer
from sale import Sale

#เรียกใช้งาน
account = Accounting("แจ็ค",10000,31)
account.showdata()
print(f"รายได้+bonus = { account._getincomm(500)}")



programmer = Programmer("jack",15000,3,"พัฒนาระบบOS")
programmer.showdata()

sale = Sale("kafiw",12500,"จอมทอง")
sale.showdata()

# print(account)
# print(programmer)
# print(sale)






