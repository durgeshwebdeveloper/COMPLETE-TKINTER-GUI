# CheckButton, Radiobutton, Scale, SpinBox

import tkinter as tk 
root = tk.Tk()
root.title("Day 03 - Checkbutton, Radio, Scale, Spinxbox")
root.geometry("400x200")

# 1. Checkbutton (Multiple Choice , tick karne wala)
check_var = tk.BooleanVar()
check_btn = tk.Checkbutton(root, text = "Main Python Sikh Rha Hoon!", variable = check_var, font = ("Arial", 11))
check_btn.pack(pady = 8)

# 2. Radiobutton (Single choice radio selection)
gender_var  = tk.StringVar(value= "Male")
# default
radio_label = tk.Label(root, text = "Gender Chuno: ", font = ("Arial, 11"))
radio_label.pack()
radio1 = tk.Radiobutton(root, text = "Male", variable = gender_var, value = "Male", font  = ("Arial", 10))
radio2 = tk.Radiobutton(root, text = "Female", variable = gender_var, value = "Female", font = ("Arial", 10))
radio1.pack()
radio2.pack()

# 3. Scale (Slider for numeric input )
scale_label = tk.Label(root, text = "Kitna Pyar Karte Ho Tkinter se?(1 to 10)", font =("Arial", 11))
scale_label.pack(pady = 4)
scale_var = tk.IntVar()
slider = tk.Scale(root,from_ = 1, to = 10, orient = 'horizontal', variable = scale_var)
slider.set(5)   #default
slider.pack()

# 4. Spinbox (Number ya string ka fixed range)
spin_label = tk.Label(root, text = "Favorite Number (1-50):", font=("Arial", 11))
spin_label.pack()
spin_var = tk.StringVar()
spinbox = tk.Spinbox(root, from_ = 1, to= 50, textvariable=spin_var, width = 8, font = ("Arial", 10))
spinbox.pack(pady= 4)

# 5. Show results():
output_label = tk.Label(root, text = "", font= ("Arial", 11, "bold"), fg = "blue", )
output_label.pack()

def show_result():
    py_status = "Haan!" if check_var.get() else "Nahi!"
    gender = gender_var.get()
    pyar = scale_var.get()
    fav_no = spin_var.get()
    msg = (f"Python Padhna: {py_status}\n" f"Gender: {gender}\n" f"Pyar(1-10): {pyar}\n" f"Favorite Number: {fav_no}")
    output_label.config(text = msg)
result_btn =  tk.Button(root, text = "Result Dikhao!", command= show_result, font = ("Arial",11))
result_btn.pack(pady = 4)
root.mainloop()