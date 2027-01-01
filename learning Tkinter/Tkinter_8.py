import tkinter as tk
from tkinter import ttk
import tkinter.font as tfont

window = tk.Tk()
window.title("Window")
window.minsize(width = 450, height = 500)
custom_font = tfont.Font(family = "Times New Roman", slant = "italic")
label = ttk.Label(text = "My App", font = custom_font, padding = 15)

user_input = tk.Entry(width = 50)
user_input.pack()

def function_button() : 
    input_text = user_input.get()
    label.config(text = input_text, font = custom_font)
    label.pack()


button = ttk.Button(text = "Click", command = function_button)
button.pack()

quit_button = ttk.Button(text = "Quit", command = window.destroy)
quit_button.pack(pady = 10)

text = tk.Text(height = 5, width = 25)
text.focus() #for cursor
text.pack(pady = 10)

sep = ttk.Separator(orient = "horizontal")
sep.pack(fill = 'x') #Draws a line between the quit button and the text widget

text.insert("1.0", chars = "Enter your comments \n") #chars = default text
#1--> The first line .0--> means the first character

text["state"] = "disabled"

def text_function() : #this function gets the data that is there on the text box and prints it on the console
    text_data = text.get("1.0", "end")
    print(text_data)

text_button = ttk.Button(text = "Get text", command = text_function)
text_button.pack()

def enable_text() : 
    text["state"] = "normal"

enable_button = ttk.Button(text = "Enable", command = enable_text)

enable_button.pack()
window.mainloop()