# CREATING YOUR FIRST GUI USING TKINTER IN PYTHON 
from tkinter import * 
from tkinter import ttk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")    # 0 = means windows ke hisaab se x and y ka position set hua hai
# root.wm_iconbitmap("durgesh.ico")
root.resizable(False, False)   # Resize nhi hoga 
root.mainloop()