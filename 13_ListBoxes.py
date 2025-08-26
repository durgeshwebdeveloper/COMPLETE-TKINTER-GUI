# LIST BOXES PYTHON TKINTER 

from tkinter import * 
from tkinter import ttk 

root = Tk()

root.title("My First GUI")
root.geometry("600x650+100+50")

def show_data():
    cursor = listbox1.curselection()
    # print(cursor)

    for item in cursor:
        print(listbox1.get(item))



course = ['Python', 'Django', 'Java', 'HTML', 'Tkinter']

listbox1 = Listbox(root, font = ('arial', 15, 'bold'), selectmode=MULTIPLE)   # If we want multiple selection at a time use selectmode = MULTIPLE
listbox1.place(x = 100, y = 50)

# Button 
btn = Button(root, command=show_data, text='Show Data', width=20, font=('arial', 15, 'bold'), bg = 'blue', fg = 'white')
btn.place(x = 100, y = 330)

for i in course:
    listbox1.insert(END, i)

root.mainloop()