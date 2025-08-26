# HOW TO USE TEXT VARIABLE StringVar() & IntVar()

from tkinter import * 
import tkinter as tk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")
# root.wm_iconbitmap("durgesh.ico")
# root.resizable(False, False)

def click():
    text1 = "hello " + text_box.get('1.0', END)
    lbl.config(text = str(text1))

# Variables 
name_var = StringVar()

entry = Entry(root,textvariable = name_var, width = 50, bd = 5,  font = ("arial", 20), bg  = "red")
entry.place(x = 0, y = 10 , relwidth = 1)

text_box = Text(root, font=("arial", 20))
text_box.place(x = 0, y = 70, relwidth= 0.50, relheight= 0.35)


Mybutton  = Button(root, text = "Click Me!", font = ("arial", 20),fg = "gold", bg = "black", command= click)
Mybutton.place(x = 200, y = 300)

lbl = Label(root,text = "", font = ("arial", 15))
lbl.place(x = 200, y =400)

root.mainloop()