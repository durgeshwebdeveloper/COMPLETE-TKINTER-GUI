# COMBO BOXES PYTHON TKINTER
from tkinter import * 
from tkinter import ttk 

root = Tk()

root.title("My First GUI")
root.geometry("600x650+100+50")

def show_data():
    print(mycombo.get())


mycombo = ttk.Combobox(root, justify= 'center', font = 'arial', width=25, state= 'readonly')
mycombo['value'] = ('Select Option', 'Python', 'Java', 'JavaScript', 'HTML')
mycombo.set('Select Option')
mycombo.place(x = 100, y = 50)

# Button
btn = Button(root, text= 'Show Data', width= 20, font = ('arial', 15, 'bold'), bg= 'blue', fg = 'white',command=show_data )
btn.place(x = 100, y = 120)

root.mainloop()