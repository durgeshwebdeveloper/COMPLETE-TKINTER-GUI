# Messagebox, filedialog(Open/Save files)

import tkinter as tk 
from tkinter import messagebox, filedialog

root = tk.Tk()
root.title("Day 06 - Messagebox & FileDialog")
root.resizable(True, True)

# 1. Messagebox Examples (info, warning, error, askyesno)
def msg_info():
    messagebox.showinfo("Info", "Yeh ek information message hai ")   # info dialog 
def msg_warn():
    messagebox.showwarning("Warning" "Yeh ek warning hai!")          # warning dialog

def msg_error():
   messagebox.showerror("Error","Kuchh galat ho gya!")        # Error dilog

def ask_yesno():
     result = messagebox.askyesno("Sawaal", "Kya aap Tkinter seekh rahe ho?")   # yes/no dialog
     messagebox.showinfo("Answer", f"Tumhara jawab: {'Yes' if result else 'No'}")

tk.Button(root, text = "Show Info", command=msg_info, font = ("Arial", 11)).pack(pady = 4)
tk.Button(root, text = "Show Warning", command=msg_warn,font = ("Arial", 11)).pack(pady = 4)
tk.Button(root, text = "Show Error", command=msg_error, font = ("Arial", 11)).pack(pady = 4)
tk.Button(root, text = "Ask Yes/No", command=ask_yesno, font = ("Arial", 11)) .pack(pady =4)

# 2. File Dialogs (Open & Save)
def open_file():
    file_path = filedialog.askopenfilename(title = "File Kholiye", filetypes = [("Text files", "*.txt"), ("All files", "*.*")])
    if file_path: 
        with open(file_path, 'r', encoding="utf-8" ) as f:
            data = f.read()
            file_content_label.config(text = f"File Data: \n{data[:80]}...")    # first 80 chars 

def save_file():
    file = filedialog.asksaveasfile(defaultextension= ".txt", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if file is not None: file.write("Yeh sample text save ho gya !")   # Tum apni marzi se likh sakte ho yaha
    file.close()

messagebox.showinfo("Done!", "File Successfully save ho gyi!")
tk.Button(root,text = "Open File", command=open_file, font = ("Arial, 11")).pack(pady=5)
tk.Button(root, text = "Save File", command=save_file,font=("Arila", 11)).pack(pady=5)

file_content_label =tk.Label(root, text = "", wraplength=390, justify="left")
file_content_label.pack(pady = 8)
root.mainloop()