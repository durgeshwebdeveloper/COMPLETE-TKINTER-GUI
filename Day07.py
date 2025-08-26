# # Tkinter & GUI Programming
 
# # 1. Create a basic Tkinter window with a title. 
import tkinter as tk 
root = tk.Tk() 
# root.title("My First Window")


# 2. Create a form with Entry fields for  Name and Age. 
tk.Label(root,text = "Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()
tk.Label(root, text = "Age").pack()
age_entry = tk.Entry(root)
age_entry.pack()


# 3. Add a Submit button to  print values from the form.
def submit():
    print("Name: ", name_entry.get())
    print("Age: ", age_entry.get())
tk.Button(root, text = "Submit", command= submit).pack()

# 4. Create Radio buttons for Gender selection. 
gender = tk.StringVar()
tk.Radiobutton(root, text = "Male", variable = gender, value = "Male").pack()
tk.Radiobutton(root, text = "Female", variable = gender, value= "Female").pack()

# 5. Create Checkbuttons for Hobbies.
cricket = tk.IntVar()
reading = tk.IntVar()
tk.Checkbutton(root, text = "Cricket", variable= cricket).pack()
tk.Checkbutton(root, text = "Reading", variable=reading).pack()

# Advanced Widgets and Layout
# 6. Create a Listbox to select favorite fruits.
fruits = tk.Listbox(root, selectmode = tk.MULTIPLE)
for fruit in ['Apple', 'Banana', 'Orange']:
    fruits.insert(tk.END, fruit)
fruits.pack() 

# 7.Create a Combobox for country selection.
from tkinter import ttk 
combo = ttk.Combobox(root, values = ["India", "USA", "UK"])
combo.pack() 
  
# 8. Create a Text area for user feedback. 
feedback = tk.Text(root, height = 5, width = 30)
feedback.pack()

# 9. Display form data using a Label after clicking  a button.
def display_data():
    msg = f"Hello,{name_entry.get()}!"
    label.config(text = msg)
label = tk.Label(root, text = "")
label.pack()
tk.Button(root, text = "Greet", command = display_data).pack()

# 10. Use grid layout to arrange widgets in rows and columns. {Sabko comment then use it }
# tk.Label(root, text = "Email").grid(row = 0, column = 0)
# tk.Entry(root).grid(row = 0, column = 1)

# Excel Data Writing with XLwings 
# 11. Save form data to Excel using XLwings.
import xlwings as xw 
def save_to_excel():
    wb  = xw.Book('form_data.xlsx')
    sheet = wb.sheet[0]
    sheet.range('A1').value = "Name"
    sheet.range('A2').value = name_entry.get()

# 12. Append multiple  entries to Excel rows dynamically.

root.mainloop()