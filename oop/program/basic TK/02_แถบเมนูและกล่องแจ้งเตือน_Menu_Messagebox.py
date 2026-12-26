from tkinter import *
import tkinter.messagebox

root = Tk()
root.title("MY GUI")
root.geometry("500x500")

#สร้างเมนู
myMeun = Menu()
root.config(menu=myMeun)

def openWindow():
    myjack = Tk()
    myjack.title("รายงานการทำงาน")
    myjack.geometry("300x320")
    myjack.mainloop()

def aboutprogram():
    tkinter.messagebox.showinfo("รายระเอียด","สร้่างโดยแจ็คกี้")

def Exitprogram():
    confirm = tkinter.messagebox.askquestion("ออกจากโปรแกรม","คุณต้องการออกจากโปรแกรมหรือไม่ ?")
    if confirm == "yes":
        root.destroy()


meunitem = Menu()
meunitem.add_command(label="New window",command=openWindow)
meunitem.add_command(label="Open")
meunitem.add_command(label="Save")
meunitem.add_command(label="about",command=aboutprogram)
meunitem.add_command(label="Exit",command=Exitprogram)

#เพิ่มเมนู
myMeun.add_cascade(label="Meun1",menu=meunitem)
myMeun.add_cascade(label="Meun2")
myMeun.add_cascade(label="Meun2")
myMeun.add_cascade(label="Meun3")








root.mainloop()