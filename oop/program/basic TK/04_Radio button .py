from tkinter import *
import tkinter.messagebox
from tkinter.colorchooser import *
from tkinter.filedialog import *

root = Tk()
root.title("MY GUI")
root.geometry("500x500")

def showchoice():
    choice=language.get()
    if choice==1:
        tkinter.messagebox.showinfo("แจ้งเตือน","คุณเลือกภาษา Python")
    elif choice==2:
        tkinter.messagebox.showinfo("แจ้งเตือน","คุณเลือกภาษา Java")
    elif choice==3:
        tkinter.messagebox.showinfo("แจ้งเตือน","คุณเลือกภาษา C")
    elif choice==4:
        tkinter.messagebox.showinfo("แจ้งเตือน","คุณเลือกภาษา C#")
  
        
language = IntVar()
language.set(1)

Radiobutton(text="python",variable=language,value=1,command=showchoice).grid(row=0,column=0)
Radiobutton(text="java",variable=language,value=2,command=showchoice).grid(row=0,column=1)
Radiobutton(text="c++",variable=language,value=3,command=showchoice).grid(row=0,column=3)
Radiobutton(text="c#",variable=language,value=4,command=showchoice).grid(row=0,column=4)

root.mainloop()
