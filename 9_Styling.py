# STYLING GUIs WITH TKINTER
from tkinter import * 
from tkinter import ttk
# import tkinter as tk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")
# root.wm_iconbitmap("durgesh.ico")
# root.resizable(False, False)

title = Label(root, text= "COURSE DETAILS", font = ("times new roman", 30, 'bold'), bg = 'white',fg = 'red', bd = 5, relief=RIDGE)    # relief = RIDGE, SUNKEN , RAISED
title.place(x = 0, y = 0, relwidth= 1)

# name = Entry(root, font= ('times new roman', 30, 'bold'),highlightthickness= 3,borderwidth=2, relief=RIDGE, fg = 'blue', show = '*' )
name = Entry(root, font= ('times new roman', 30, 'bold'),highlightthickness= 3,borderwidth=2, relief=RIDGE, fg = 'blue')
name.place( x= 0, y = 100, relwidth= 1)

# name = ttk.Entry(root, font=('times new roman', 30, 'bold'))
# name.place(x = 0, y = 100, relwidth= 1)


btn = Button(root, text='Course Details', font = ('times new roman ', 30, 'bold'), bg = 'blue', fg = 'white', activebackground='red', activeforeground='white', bd = 2, relief=RAISED, cursor='hand2')
btn.place(x = 120, y = 200, relwidth= 0.13, width=200)



root.mainloop()