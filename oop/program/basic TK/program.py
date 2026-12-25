from tkinter import *

root = Tk()
root.title("MY GUI")

#ใส่ข้อความในหน้าจอ
mylabel1 = Label(root,text="hello wrld",fg="red",font=50,bg="yellow").pack()
mylabel2 = Label(root,text="jack0644",fg="white",bg="black",font=100).pack()
mylabel3 = Label(text="hello wrld").pack()


#กำหดขนาดหน้าต่าง    
root.geometry("500x400+0+0")
root.mainloop()


# jack = Tk()
# jack.title("MY GUI2")

# jack.geometry("500x400+0+0")
# jack.mainloop()
