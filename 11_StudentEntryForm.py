from tkinter import * 
from tkinter import ttk 

root = Tk()

root.title("My First GUI")
root.geometry("600x650+100+50")

# Function Declaration
def show_data():
    if check_var.get() == 'ON':
        get_data = f"Name:{name_var.get()}\nEmail: {email_var.get()}\nGender: {gender_var.get()}"
        my_data.config(text  = get_data, font = ('arial', 15, 'bold'))
    else:
        my_data.config(text  = "Please Accept Out Terms & Conditions!")

title_name = Label(root, text = "STUDENT ENTRY FORM", font = ("arial", 36, 'bold'),bg= 'white', fg = 'blue')
title_name.pack(side = TOP)

main_frame = Frame(root, bd =  3, relief=RIDGE, bg = 'white')
main_frame.place(x = 20, y = 70, width= 550, height= 580)

# Lables
name = Label(main_frame, text = 'Student Name', font= ('arial', 15, 'bold'))
name.grid(row  = 0, column= 0, padx = 10, pady = 10, sticky=W)

email = Label(main_frame, text = "Student Email", font = ("arial", 15, 'bold'))
email.grid(row = 1, column= 0, padx= 10, pady= 10, sticky=W)

gender = Label(main_frame, text = 'Gender', font = ('arial', 15, 'bold'))
gender.grid(row = 2, column= 0, padx = 10, pady= 10, sticky= W)

# Variables 
name_var = StringVar()
email_var = StringVar()
gender_var = StringVar()
check_var = StringVar()


# Entry 
name_entry = Entry(main_frame, font=('arial', 15, 'bold'), width= 30, highlightthickness= 2, textvariable= name_var)
name_entry.grid(row=0, column=1, padx= 10, pady=10, sticky=W)

email_entry = Entry(main_frame, font=('arial', 15, 'bold'), width= 30, highlightthickness= 2, textvariable=email_var)
email_entry.grid(row=1, column=1, padx= 10, pady=10, sticky=W)


# RadioButton 
male  = Radiobutton(main_frame, text= 'male', value='male', font=('arial', 15, 'bold'), variable=gender_var)
male.grid(row = 2, column=1, padx= 10, pady=10, sticky= W)
gender_var.set('male')

female  = Radiobutton(main_frame, text= 'female', value= 'female' ,font=('arial', 15, 'bold') , variable=gender_var)
female.grid(row = 3, column=1, padx= 10, pady=10, sticky= W)


# Checkbutton 
chek_btn = Checkbutton(main_frame, text = 'Agree Our Terms & Coonditions',font = ('arial', 15, 'bold'), variable=check_var, onvalue='ON', offvalue='OFF')
chek_btn.grid(row = 4, column= 1, pady = 10, sticky= W)
check_var.set("OFF")

# Button
btn = Button(main_frame, text= 'Show Data', width= 20, font = ('arial', 15, 'bold'), bg= 'blue', fg = 'white',command=show_data )
btn.grid(row = 5, column= 1, pady = 10, sticky= W)

my_data = Label(main_frame, text ="", font= ("arial", 15, 'bold'))
my_data.grid(row = 6, column=1, padx= 10, pady=10,sticky=W)
root.mainloop()