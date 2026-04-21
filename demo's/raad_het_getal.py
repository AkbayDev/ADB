import tkinter as tk
from tkinter import messagebox
import random

class RaadHetGetal:
    def __init__(self, root):
        self.root = root
        self.root.title("Raad het Getal")
        self.root.geometry("400x350")
        
        self.geheim_getal = random.randint(1, 100)
        self.pogingen = 0
        
        # --- UI Elementen Maken ---
        self.titel_label = tk.Label(root, text="Raad een getal tussen 1 en 100!", font=("Helvetica", 14))
        self.titel_label.pack(pady=20)
        
        self.invoer = tk.Entry(root, font=("Helvetica", 14), width=10, justify="center")
        self.invoer.pack(pady=10)
        
        self.raad_knop = tk.Button(root, text="Raad", command=self.controleer_gok, font=("Helvetica", 12))
        self.raad_knop.pack(pady=10)
        
        self.feedback_label = tk.Label(root, text="Voer je eerste gok in...", font=("Helvetica", 12))
        self.feedback_label.pack(pady=20)
        
        self.reset_knop = tk.Button(root, text="Nieuw Spel", command=self.reset_spel, state=tk.DISABLED)
        self.reset_knop.pack(pady=10)
        
        # Zorg dat de window direct naar voren komt 
        self.root.attributes('-topmost', True)
        self.root.update()
        self.root.attributes('-topmost', False)
        
    def controleer_gok(self):
        try:
            gok = int(self.invoer.get())
            self.pogingen += 1
            
            if gok < self.geheim_getal:
                self.feedback_label.config(text=f"Te laag! (Pogingen: {self.pogingen})", fg="blue")
            elif gok > self.geheim_getal:
                self.feedback_label.config(text=f"Te hoog! (Pogingen: {self.pogingen})", fg="red")
            else:
                self.feedback_label.config(text=f"Correct! Geraden in {self.pogingen} pogingen 🎉", fg="green")
                self.raad_knop.config(state=tk.DISABLED)
                self.reset_knop.config(state=tk.NORMAL)
                
        except ValueError:
            # Als de gebruiker letters typt in plaats van een getal
            messagebox.showwarning("Ongeldige invoer", "Voer a.u.b. een heel getal in.")
            
        self.invoer.delete(0, tk.END) # Maak het invoerveld leeg voor de volgende gok
        
    def reset_spel(self):
        self.geheim_getal = random.randint(1, 100)
        self.pogingen = 0
        self.feedback_label.config(text="Nieuw spel gestart. Raad het getal!", fg="black")
        self.raad_knop.config(state=tk.NORMAL)
        self.reset_knop.config(state=tk.DISABLED)

if __name__ == "__main__":
    rootWindow = tk.Tk()
    app = RaadHetGetal(rootWindow)
    rootWindow.mainloop()