import tkinter as tk
from tkinter import ttk
import tkinter.font as tfont

window = tk.Tk()
window.title("Window")
window.minsize(width = 450, height = 500)
custom_font = tfont.Font(family = "Times New Roman", slant = "italic")
label = ttk.Label(text = "My App", font = custom_font, padding = 15)
label.pack()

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



checkbutton1 = ttk.Checkbutton(text = "Agree With the terms and conditions?", command = checkbutton_function, variable = check_button_value_string, onvalue = "Yes", 
                               offvalue = "No") #onvalue and offvalue are used to set the value of the checkbutton when it is checked and unchecked respectively. The default value of the checkbutton is 0 when it is unchecked and 1 when it is checked. But we can change it to any value we want using onvalue and offvalue.
enable_button.pack(pady = 10)
checkbutton1.pack(pady = 10)

#Combobox is a mixture of list box and entry widget. It allows the user to select an option from a list of options or enter a custom value. 
selected_country = tk.StringVar() #This variable is used to store the value of the combobox. It can be used to check which option is selected in the combobox.
countries = ttk.Combobox(textvariable = selected_country, values = ["India", "USA", "UK", "Canada", "Australia"])
countries["state"] = 'readonly'
countries.pack(pady = 10)

def display_country(event) : 
    label = ttk.Label(text = f"Selected Country : {selected_country.get()}", font = custom_font, padding = 10)
    label.pack()
    print(selected_country.get())

countries.bind("<<ComboboxSelected>>", display_country) #This event is triggered when the user selects an option from the combobox.

#Listbox is a widget that allows the user to select one or more options from a list of options. It can be used to display a list of items and allow the user to select one or more itmes
food_items = ("Pizza", "Burger", "Pasta", "Garlic Bread", "Machos", "Salad")
fav_food = tk.StringVar(value = food_items) #This variable is used to store the value of the listbox. It can be used to check which option is selected in the listbox.

food_list = tk.Listbox(listvariable = fav_food, height = 6, selectmode = "extended") #selectmode = "extended" allows the user to select multiple options from the listbox. 
food_list.pack(pady = 10)

def get_fav_food(event) : 
    selected_food = food_list.curselection() #This method returns a tuple of the indices of the selected items in the listbox.
    for index in selected_food : 
        print(food_list.get(index)) #This method returns the value of the item at the given index

food_list.bind("<<ListboxSelect>>", get_fav_food) #This event is triggered when the user selects an option from the listbox and prints it on the console.

#Spinbox
counter = tk.IntVar(value = 10)

def get_spinbox_value() : 
    print("Current Spinbox Value :", spin_box.get())

spin_box = ttk.Spinbox(from_ = 0, to = 20, textvariable = counter, width = 5, wrap = True, command = get_spinbox_value) #wrap = True allows the user to wrap around the values when the user 
#reaches the maximum or minimum value. For example, if the user reaches the maximum value and clicks on the up arrow, the value will wrap around to the minimum value.
# Similarly, if the user reaches the minimum value and clicks on the down arrow, the value will wrap around to the maximum value.
spin_box = ttk.Spinbox(values = (10, 15, 20, 25), textvariable = counter, width = 5, wrap = True, command = get_spinbox_value) #values should be a tuple object
spin_box = ttk.Spinbox(values = tuple(range(0, 21, 5)), textvariable = counter, width = 5, wrap = True, command = get_spinbox_value) #Here the values 
#is a range object hence, we had to type cast it into a tuple object.
spin_box.pack(pady = 10)

print("Initial Value : ", spin_box.get())
window.mainloop()