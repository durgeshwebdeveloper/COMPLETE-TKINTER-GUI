# Variables: StringVar(), IntVar(), BooleanVar()

import tkinter as tk 
root  = tk.Tk()
root.title("Day 05 - Tkinter Variable Demo")
root.geometry("430x370")
root.resizable(True, True)

# 1. StringVar, Example (Entry & Label Auto Bind)
name_var = tk.StringVar()
label1 = tk.Label(root, text =  "Naam Daalo: ", font = ("Arial", 12))
label1.pack()
entry1 = tk.Entry(root, textvariable= name_var, font = ("Arial", 12), width = 25)
entry1.pack(pady = 4)

show_label = tk.Label(root, textvariable=name_var, font=("Arial", 12, "bold"), fg = "green")
show_label.pack(pady = 7)

# 2. IntVAr Example (Radiobutton)
age_var = tk.IntVar(value= 18)
age_label = tk.Label(root, text = "Apni Age Select Karo: ", font = ("Arial", 12))
age_label.pack()
radio1 = tk.Radiobutton(root, text = "18", variable = age_var, value=18, font = ("Arial", 11))
radio2 = tk.Radiobutton(root, text = "21",  variable = age_var, value = 21, font = ("Arial", 11))
radio3 = tk.Radiobutton(root, text = "25", variable=age_var, value = 25, font= ("Arial", 11))

radio1.pack(anchor = 'w', padx = 80)
radio2.pack(anchor = 'w', padx = 80)
radio3.pack(anchor = 'w', padx = 80)

# 3. BooleanVar Example (Checkbutton)
bool_var = tk.BooleanVar()
checkbtn = tk.Checkbutton(root, text = "Main Ghar Par Hoon?", variable=bool_var, font = ("Arial", 12))
checkbtn.pack(pady = 6)

# 4. Button to show results 
output = tk.Label(root, text = "", font = ("Arial", 12, "bold"), fg = "#2c1eaa")
output.pack(pady = 10)

def show_info():
    naam  = name_var.get()
    age = age_var.get()
    home = "Haan" if bool_var.get() else "Nahi"
    msg = f"Naam : {naam}\n Age: {age}\n Ghar par ho? {home}"
    output.config(text = msg)
btn = tk.Button(root, text = "Info Dikhao", command=show_info, font = ("Arial", 12))
btn.pack()
 
root.mainloop()