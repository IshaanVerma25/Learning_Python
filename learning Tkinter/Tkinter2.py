import tkinter as tk
import tkinter.font as tfont

window = tk.Tk() #creates the object window
window.title("My Application") #Adds a title to the window. The default title is Tkinter
window.minsize(width = 950, height = 1000)
font = tfont.Font(family = "Times New Roman", size = 15, weight = "bold")
label = tk.Label(text = "Hello World", font = font) #This class creates label object which adds text to our window 
label.config(font = ("Courier New", 67)) #config() function adds extra configuration to label
label.pack(side = "top") #tk.label() wont work without tk.pack(); it is the geometry manager
window.mainloop() #opens the window