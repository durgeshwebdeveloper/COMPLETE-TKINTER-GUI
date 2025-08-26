# CREATING INPUT FIELDS WITH TKINTER
from tkinter import * 
# import tkinter as tk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")
# root.wm_iconbitmap("durgesh.ico")
# root.resizable(False, False)

entry = Entry(root, width = 50, font = ("arial", 15))
entry.pack(padx = 20, pady=20)

def click():
    lbl = Label(root, text="Please Follow me Baby!!", font = ("arial", 15))
    lbl.pack()

# #  Uncomment karne se jo entry mein likhoge oh bhi button click se show hoga
# def click():
#     text1 = "hello " + entry.get()
#     lbl = Label(root, text = text1, font = ("arial", 15))
#     lbl.pack()



Mybutton  = Button(root, text = "Click Me!", font = ("arial", 20),fg = "gold", bg = "black", command= click)
Mybutton.pack(padx = 50, pady = 50)

root.mainloop()