# Introduction  + Simple Tkinter Window (with label & Button)
# DAY 01 -- Tkinter Window, Title, Size, Label , Button + Command

# Tkinter module import karo
import tkinter as tk 

# Main window create karo 
root  = tk.Tk()

# Window ka title set karo 
root.title("Day 01- Bhai ka Tkinter Start", )

# Window ka size set karo (width x height)
root.geometry("300x200") # yeh window 300px wide aur 200px tall hogi

# Window ko resize karne dena ya nahi
# True  = allow resize, False = Not allow
root.resizable(True, True)   # Dono false hai, mtlb user window ka size change nhi kr skta

# Label bnaate hai (Jo screen pe text dikhata hai)
label = tk.Label(root,text = "Hello Bhai! Yeh Tkinter hai") #(font = ("Arial", 14), bg  = "red", fg = "white", padx = 13, pady = 94, borderwidth=3,relief="sunken")

label.pack(pady = 20)  
 # Screen pe dikhaane ke liye pack() ka use hota hai
 # pady = upar neeche space

 # Button bnaate hai (Abhi kuchh kaam nhi karega)
button = tk.Button(root,text = "Kuchh Nhi Hoga Click Se")
button.pack()

# Button bnaate hain, ab command bhi add karte hai 
def button_click():
    label.config(text = "Button Dabaya!")  # Button dabaane pr label ka text change ho jaayega bhai
button = tk.Button(root, text = "Mujhe Dabao!", font = ('Arial', 12), command= button_click)
button.pack(pady= 10)        #(side="bottom", anchor="sw", fill = "y")

# # Yeh last line GUI ko chalata hai jb tk user band nhi krta 
# GUI ko start krne ke liye (ye last line bhoolna kabhi nhi)
root.mainloop()


