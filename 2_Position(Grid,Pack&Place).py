# POSITIONING WITH TKINTER'S GRID(), PACK() & PLACE() SYSTEM
from tkinter import * 
# import tkinter as tk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")
# root.wm_iconbitmap("durgesh.ico")
# root.resizable(False, False)

lbl1 = Label(root, text = "Code With Durgesh")
lbl1.pack(side = LEFT)   # side = TOP, BOTTOM, LEFT, RIGHT  { By default TOP mein rahta hai}

lbl2 = Label(root, text = "Code With DurexDurgesh", font = ("times new roman", 15, "bold"))
lbl2.grid(row = 0, column=0)   # Set row and column 


lbl3 = Label(root, text = "Code With DurexDurgesh", font = ("times new roman", 15, "bold"))
lbl3.place(x=100, y=100)   # Set the coordinate of x and y position  
root.mainloop()