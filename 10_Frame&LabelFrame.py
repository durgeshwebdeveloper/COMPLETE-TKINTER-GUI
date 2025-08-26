# STUDENT ENTRY FORM
from tkinter import *

root   = Tk()
root.title("My First GUI")
root.geometry("1439x800+0+0")

# Frame & Lable Frame
frame1 = Frame(root, bg = 'white', bd = 5, relief=RIDGE)
frame1.place(x = 50, y = 50, width = 450, height= 300)

lable_frame  = LabelFrame(root, text = 'Student Information', font = ("arial", 12 , 'bold'))
lable_frame.place(x = 530 , y = 50, width= 450, height=300)




root.mainloop()