import tkinter as tk
from tkinter import ttk, messagebox

def bewaar():
    print(entryLabel1.get())  # This will print the content of the entry widget to the console

rootWindow = tk.Tk()
rootWindow.title("Root Window")
rootWindow.geometry("800x600")

label1 = tk.Label(rootWindow, text="This is the root window")
label1.grid(column=0, row=0, padx=10, pady=10)

entryLabel1 = tk.Label(rootWindow, text="Enter something:")
entryLabel1.grid(column=0, row=1, padx=10, pady=10)

buttonlabel1 = tk.Button(rootWindow, text="Click Me", command=bewaar)
buttonlabel1.grid(column=0, row=2, padx=10, pady=10)

# Force the window to appear on top of other windows
rootWindow.attributes('-topmost', True)
rootWindow.update() # Forces the window to render immediately
rootWindow.attributes('-topmost', False) # Turns off the "always on top" behavior so you can use other apps

rootWindow.mainloop()