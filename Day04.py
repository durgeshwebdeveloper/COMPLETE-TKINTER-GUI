# Styling - Fonts, Colors, Padding , Width, Height

import tkinter as tk

root = tk.Tk()
root.title("Day 04 -Widget Styling , Fonts, Colors")
root.geometry("420x240")
root.resizable(True, True)

# 1. Label Font, Color, Padding, Width Demo
label = tk.Label(root,  text = "Stylish Label", font = ("Comic Sans MS", 18, "bold", "italic"),   # font family, size, style  
fg   = '#0a4d1c',  #text color foreground  
# bg = "#e4ffec",  # background color
width = 20,  # width in characters
height=2, # height in lines 
padx = 12,  # left/ right space inside widget 
pady = 8   # top/bottom space inside widget
)
label.pack(pady = 12)

# 2. Button Styling + Hover Effect 
def on_hover(e):
    button.config(bg = "#9dfc99", fg = "black")

def on_leave(e):
    button.config(bg = "#319c51", fg = "red")

button = tk.Button( root, text = "Styled Button", font =("Arial", 14, "bold"), fg = "white", bg = "#319c51",    # background 
activebackground="#70f5c4",      # on click/acticve 
bd  = 3, # border                   
relief= "solid",  # border style: flat/raised/sunken/ solid/ groove/ ridge
 padx = 10, pady = 7)
button.pack(pady = 7)

button.bind("<Enter>", on_hover)   # Mouse hover par color change 
button.bind("<Leave>" , on_leave)   # Mouse hataane par waha se 

# 3. Entry - Custom Width, Font, Color
entry =tk.Entry(root, font = ("Consolas", 13), width  = 22, fg = "#0b326e", bg = "#ccedfc", bd = 2, relief='sunken')
entry.pack(pady = 10)
root.mainloop()