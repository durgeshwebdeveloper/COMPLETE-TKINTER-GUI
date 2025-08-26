# MESSAGES BOXES WITH TKINTER 
from tkinter import *
import tkinter as tk 
from tkinter import messagebox


root = Tk()
root.title("My first GUI")
root.geometry("580x600+100+50")

def message():
    messagebox.showinfo("Success", "Successfully Submitted")

def message1():
    messagebox.showerror("Error", "Please Enter Valid Number")

def message2():
    messagebox.showwarning("Show Warninig", "This is a Warning")

btn = Button(root, text = "Button", font = "arial", bg = "black", fg = "gold", command=message)
btn.place(x = 100, y = 50)

    
btn = Button(root, text = "Button1", font = "arial", bg = "black", fg = "gold", command=message1)
btn.place(x = 200, y = 50)

    
btn = Button(root, text = "Button2", font = "arial", bg = "black", fg = "gold", command=message2)
btn.place(x = 300, y = 50)



root.mainloop()