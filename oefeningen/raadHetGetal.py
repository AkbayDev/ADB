import tkinter as tk
from tkinter import messagebox
import random

number = random.randint(1, 100)
amountGuesses = 0

def controleer():
    global amountGuesses
    guess = inputEntry.get()
    guess = int(guess)
    amountGuesses += 1

    if amountGuesses == 1:
        label.grid(column=0, row=2, padx=10, pady=20)
    
    if guess < number:
        label1.config(text=f"Too low!", fg="red")
    elif guess > number:
        label1.config(text=f"Too high!", fg="blue")
    else:
        label1.config(text=f"Congratulations! You guessed the number!" , fg="green")
        buttonLabel.config(state="disabled")
        
    label.config(text=f"Aantal pogingen: {amountGuesses}")
    
def reset():
    global amountGuesses
    amountGuesses = 0
    label.grid_forget()
    inputEntry.delete(0, tk.END)
    buttonLabel.config(state="normal")

rootWindow = tk.Tk()
rootWindow.title("Raad het Getal")
rootWindow.geometry("400x350")
rootWindow.config(bg="#000000")

TitleLabel = tk.Label(rootWindow, text="Raad het Getal!", font=("Helvetica", 14))
TitleLabel.grid(column=0, row=0, padx=10, pady=20)

inputLabel = tk.Label(rootWindow, text="Raad een getal tussen 1 en 100!", font=("Helvetica", 14))
inputLabel.grid(column=0, row=1, padx=10, pady=20)

label1 = tk.Label(rootWindow, text="", font=("Helvetica", 14))
label1.grid(column=0, row=3, padx=10, pady=20)  

label = tk.Label(rootWindow, text=f"Aantal pogingen: {amountGuesses}", font=("Helvetica", 14))

inputEntry = tk.Entry(rootWindow, font=("Helvetica", 14), width=10, justify="center")
inputEntry.grid(column=0, row=4, padx=10, pady=20)

buttonLabel = tk.Button(rootWindow, text="Raad", command=controleer,font=("Helvetica", 12))
buttonLabel.grid(column=0, row=5)

buttonReset = tk.Button(rootWindow, text="Reset", command=lambda: reset(), font=("Helvetica", 12))
buttonReset.grid(column=0, row=6)

rootWindow.mainloop()