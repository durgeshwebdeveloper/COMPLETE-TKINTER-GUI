# MENU BAR WITH TKINTER 
from tkinter import * 
from tkinter import ttk 
from tkinter import messagebox

root = Tk()

root.title("My first GUI")
root.geometry("580x600+100+50")

def student_data():
    messagebox.showinfo('Succes', 'Fantastic!!!!!!!')

MyMenu = Menu(root)
StudentMenu = Menu(MyMenu, tearoff=0)
StudentMenu.add_command(label = 'New File', command=student_data)
StudentMenu.add_command(label = 'New Window', command = student_data)

MyMenu.add_cascade(label='File', menu = StudentMenu)

root.config(menu=MyMenu)

root.mainloop()
