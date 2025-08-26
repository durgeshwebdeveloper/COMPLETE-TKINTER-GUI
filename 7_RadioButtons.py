# RADIO BUTTON WITH TKINTER 
from tkinter import * 
# import tkinter as tk 

root = Tk()
root.title("My First GUI")
root.geometry("500x500+0+0")
# root.wm_iconbitmap("durgesh.ico")
# root.resizable(False, False)

def gender_get():
    print(gender.get())

gender = StringVar()
male = Radiobutton(root, variable=gender, value='male', text = "Male", font = ('times new roman',20, 'bold'))
male.place(x = 50, y = 50)
gender.set('male')

female = Radiobutton(root, variable=gender, value = 'female', text = "Female", font = ("times new roman", 20 , "bold"))
female.place(x = 200, y= 50)

button = Button(root, text = "Click Me!", font=("times new roman", 20, 'bold'), command=gender_get)
button.place(x = 150, y= 100)

root.mainloop()
