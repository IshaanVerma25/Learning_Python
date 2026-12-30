import tkinter as tk
import tkinter.font as tfont
from tkinter import ttk

window = tk.Tk()
window.minsize(width = 500, height = 600)
label = tk.Label()
custom_font = tfont.Font(family = "Times New Roman", weight = 'bold')

def button_function() : 
    input_text = user_input.get()
    label.config(text = input_text, font = custom_font)
    label.pack(side = "top")
    
user_input = tk.Entry(width = 50) #The Entry class is used to create an entry field in our window
user_input.pack()

label.pack(side = "top")

button = tk.Button(text = "Press", command = button_function)
quit_button = tk.Button(text = "Quit", command = window.destroy)
quit_button.pack()
button.pack()
window.mainloop()
