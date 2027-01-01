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
button.pack(pady = 10)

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

check_button_value_int = tk.IntVar() #This variable is used to store the value of the checkbutton. It can be used to check if the checkbutton is checked or not
check_button_value_string = tk.StringVar() #This variable is used to store the value of the checkbutton. It can be used to check if the checkbutton is checked or not

def checkbutton_function() : 
   # print(check_button_value_int.get(), type(check_button_value_int.get())) 
    print(check_button_value_string.get(), type(check_button_value_string.get()))

check_button_value_string = tk.StringVar() #This variable is used to store the value of the checkbutton. It can be used to check if the checkbutton is checked or not
def radiobutton_function() : 
    print(check_button_value_string.get())


checkbutton1 = ttk.Checkbutton(text = "Agree With the terms and conditions?", command = checkbutton_function, variable = check_button_value_string, onvalue = "Yes", 
                               offvalue = "No") #onvalue and offvalue are used to set the value of the checkbutton when it is checked and unchecked respectively.
#The default value of the checkbutton is 0 when it is unchecked and 1 when it is checked. But we can change it to any value we want using onvalue and offvalue.

radiobutton1 = ttk.Radiobutton(text = "Male", value = "Male", variable = check_button_value_string, command = radiobutton_function)
radiobutton2 = ttk.Radiobutton(text = "Female", value = "Female", variable = check_button_value_string, command = radiobutton_function)
enable_button.pack(pady = 10)
checkbutton1.pack(pady = 10)
radiobutton1.pack(pady = 10)
radiobutton2.pack(pady = 10)
window.mainloop()
