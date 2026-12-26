from tkinter import *
import tkinter.messagebox
from tkinter.colorchooser import *
from tkinter.filedialog import *

root = Tk()
root.title("MY GUI")
root.geometry("500x500")

def selectcolor():
    color = askcolor()
    mylabel = Label(text="สีที่เลือก",bg=color[1]).pack()

def selectFile():
    fileopen = askopenfilename()
    filecontent  = open(fileopen,encoding="utf8")
    mylabel = Label(text=filecontent.read()).pack()


btn1 = Button(text="เลือกสี",command=selectcolor).pack()   
btn2 = Button(text="เลือกไฟล์",command=selectFile).pack()   





root.mainloop()