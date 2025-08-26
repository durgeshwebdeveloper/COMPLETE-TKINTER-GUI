# SCROLL BAR WITH TKINTER 
from tkinter import * 
from tkinter import ttk 
from tkinter import messagebox

root = Tk()

root.title("My first GUI")
root.geometry("580x600+100+50")

myFrame = Frame(root, bd = 3, relief=RIDGE)
myFrame.place(x = 200, y = 50, width= 200, height=250)

scroll_x = Scrollbar(myFrame, orient=HORIZONTAL)
scroll_x.pack(side = BOTTOM, fill= X)

scroll_y  = Scrollbar(myFrame, orient=VERTICAL)
scroll_y.pack(side = RIGHT, fill=Y)


mylist = Listbox(myFrame, font = ('arial', 14, 'bold'), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
mylist.pack()

for i in range (0, 21):
    mylist.insert(END, f'Durgesh ka life Partner Mrs.Sanju: {i}')


root.mainloop()