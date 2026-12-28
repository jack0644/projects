from tkinter import *

root = Tk()
root.title("MY GUI")
root.geometry("500x500")

def showchoice():
    print(f"ภาษาPython{language1.get()}")

language1 = IntVar()
Checkbutton(text="python",variable=language1).pack(anchor=W)
language2 = IntVar()
Checkbutton(text="java",variable=language2).pack(anchor=W)
language3 = IntVar()    
Checkbutton(text="c++",variable=language3).pack(anchor=W)
language4 = IntVar()
Checkbutton(text="c#",variable=language4).pack(anchor=W)

Button(text="แสดงผล",command=showchoice).pack(anchor=W)
root.mainloop()