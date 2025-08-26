# Entry Box, Input Fetch, bind(), Multi-Buttons 

import tkinter as tk 
root = tk.Tk()
root.title("Day02 - Entry, Input & Buttons ")
root.geometry("400x280")
root.resizable(False,False)

# Ek Lable - Instruction ke liye 
label  = tk.Label(root, text = "Apna Naam Dalo Niche", font = ("Arial",12))
label.pack(pady= 8)

# Entry Box (Input lene ke liye)
entry = tk.Entry(root, font = ("Arial", 12), width = 25)
entry.pack(pady = 5)

# Output Label (Yaha input ka response dikhega)
output_label = tk.Label(root,text = "", font= ("Arial", 12,"bold"), fg = "green")
output_label.pack(pady =12)

# Input fetch aur label update function 
def show_name():
    naam = entry.get()
    if naam.strip():
     output_label.config(text = f"Namaste, {naam}!")
    else:
       output_label.config(text = "Kuchh Input Daalo Bhai.....")

# Dusra function (Button 2 ke liye)
def clear_all():
   entry.delete(0, tk.END)
   output_label.config(text = "Input Clear Ho Gya !")

# Multi-Buttons 

btn_show = tk.Button(root, text = "Naam Dikhao", command = show_name ,font = ("Arial",11))
btn_show.pack(pady = 3) 

btn_clear = tk.Button(root, text = "Sab Clear Kar do", command = clear_all, font = ("Arial", 11))
btn_clear.pack(pady  =3 )


# Bind Example : Enter press jaise hi Naam show karo 
def on_enter_press(event):
   show_name()
entry.bind("<Return>", on_enter_press)    # Return = Enter Key

# GUI START 
root.mainloop()