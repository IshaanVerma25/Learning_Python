'''A Frame in Tkinter is something which provides us flexibility while
   laying out multiple components in our window. It is just like having multiple
   subwindows within a particular window.'''

import tkinter as tk
from tkinter import ttk

window = tk.Tk()
my_frame = ttk.Frame()
my_frame.pack(side = "left", fill = "both", expand = True)

label1 = tk.Label(my_frame, text = "Hello World!", bg = "red")
label1.pack(side = "bottom", fill = 'both', expand = True)

label2 = tk.Label(window, text = "Good morning", bg = "green")
label2.pack(side = "top", fill = 'both', expand = True)

label3 = tk.Label(window, text = "Python is fun!", bg = "blue")
label3.pack(side = "top", fill = 'both', expand = True)

window.mainloop()