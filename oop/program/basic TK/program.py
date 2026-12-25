# from tkinter import *

# root = Tk()
# root.title("MY GUI")

# #ใส่ข้อความในหน้าจอ
# mylabel1 = Label(root,text="hello wrld",fg="red",font=50,bg="yellow").grid(row=0, column=0)
# mylabel2 = Label(root,text="jack0644",fg="white",bg="black",font=50).grid(row=1, column=0)
# mylabel3 = Label(text="hello wrld",fg="blue",bg="yellow",font=50).grid(row=2,column=0)



from tkinter import *

root = Tk()
root.title("MY GUI")

#ใส่ข้อความในหน้าจอ
mylabel1 = Label(root,text="hello wrld",fg="red",font=50,bg="yellow").pack()



#ใส่ปุ่ม

def showMessage():
    Label(root,text="hello wrld",fg="red",font=50,bg= "black").pack()

# #ใส่ปุ่ม
btn = Button(root,text="บันทึก",fg="white",bg="red",command=showMessage).pack()
btn = Button(root,text="ยกเลิก",fg="white",bg="black",command=root.destroy).pack()


#กำหดขนาดหน้าต่าง    
root.geometry("500x400+0+0")
root.mainloop()


# jack = Tk()
# jack.title("MY GUI2")

# jack.geometry("500x400+0+0")
# jack.mainloop()
