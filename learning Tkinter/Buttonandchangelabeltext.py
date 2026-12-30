import tkinter as tk
import tkinter.font as tfont

windows = tk.Tk()
windows.title("Window")
windows.minsize(width = 450, height = 500)
custom_font = tfont.Font(family = "Times New Roman", size = 15, weight = "bold")
# label = tk.Label(text = "My App", font = custom_font)
windows.config(bg = "magenta")
# label.config(text = ("Attendance_App", 30), bg = "magenta")
# label.pack(side = "top")

counter = 0
def function() : 
    global counter
    counter += 1
    label = tk.Label(text = f"The button got pressed {counter} times", bg = "magenta", font = custom_font)
    label.pack(side = "top")

button = tk.Button(text = "Press", command = function)

button.pack()
windows.mainloop()