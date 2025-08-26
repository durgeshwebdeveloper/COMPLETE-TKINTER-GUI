# CHECKBOXES WITH TKINTER

from tkinter import * 
# import tkinter as tk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")
# root.wm_iconbitmap("durgesh.ico")
# root.resizable(False, False)

def check_get_value():
    print(check_var.get()) 

# Uncomment for Integer value 
# check_var = IntVar()   # for only integer value
# check_btn = Checkbutton(root, variable=check_var, onvalue = 1, offvalue=0, text = "Agree Your Terms & Conditions")

check_var = StringVar()
check_btn = Checkbutton(root, variable=check_var, onvalue='ON', offvalue="OFF", text="Agree Your Terms & Conditions" )
check_btn.place(x =50, y=50)
check_var.set('0')

btn = Button(root, text = "Click Me!", font = ('times new roman', 20, 'bold'), command=check_get_value)
btn.place(x = 150, y= 100)



root.mainloop()