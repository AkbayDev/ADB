import sqlite3
from oefeningen.persoon import Persoon

class Student:
    def __init__(self, persoon_object: Persoon, student_id=None):
        if persoon_object.leeftijd >= 19:
            raise ValueError("Te oud voor deze studenteninschrijving.")
        self.persoon = persoon_object
        self.id = student_id

    #heeft geen object uit student nodig dus staticmethod
    #verbindind met de database en voort een query uit
    @staticmethod
    def execute_query(query, params=(), fetch=False):
        with sqlite3.connect('studentensysteem.db') as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            if fetch:
                return cursor.fetchall()
            conn.commit()

    #heeft geen object uit student nodig dus staticmethod
    #query om tabel te maken en roept de vorige functie op om te executen
    @staticmethod
    def create_table():
        query = """CREATE TABLE IF NOT EXISTS studenten (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    voornaam TEXT NOT NULL,
                    achternaam TEXT NOT NULL,
                    leeftijd INTEGER)"""
        Student.execute_query(query)

    #als er geen id is dan maakt het een nieuwe aan en als er wel een is dan gaat het de values updaten
    #querys om studenten te maken en toe te voegen met de execute methode om te executen
    def save(self):
        if self.id is None:
            query = "INSERT INTO studenten (voornaam, achternaam, leeftijd) VALUES (?, ?, ?)"
            Student.execute_query(query, (self.persoon.voornaam, self.persoon.achternaam, self.persoon.leeftijd))
            print(f"Student {self.persoon.voornaam} toegevoegd.")
        else:
            query = "UPDATE studenten SET voornaam=?, achternaam=?, leeftijd=? WHERE id=?"
            Student.execute_query(query, (self.persoon.voornaam, self.persoon.achternaam, self.persoon.leeftijd, self.id))
            print(f"Student {self.persoon.voornaam} bijgewerkt.")


#main functie om programma te runnen
def toon_menu():
    print("\n--- Student Beheer Systeem ---")
    print("1. Nieuwe student toevoegen")
    print("2. Alle studenten bekijken")
    print("3. Student updaten (op ID)")
    print("4. Afsluiten")
    return input("Maak een keuze (1-4): ")

def main():
    # Zorg dat de tabel bestaat bij opstarten
    Student.create_table()

    while True:
        keuze = toon_menu()

        if keuze == '1':
            print("\n--- Voeg een student toe ---")
            try:
                v_naam = input("Voornaam: ")
                a_naam = input("Achternaam: ")
                leeftijd = int(input("Leeftijd: "))

                # Maak persoon object (validatie gebeurt in de setters)
                p = Persoon(v_naam, a_naam, leeftijd)
                # Maak student object (validatie op leeftijd < 19)
                s = Student(p)
                s.save()
            except ValueError as e:
                print(f"Fout: {e}")
            except Exception as e:
                print(f"Er is iets onverwachts misgegaan: {e}")

        elif keuze == '2':
            print("\n--- Huidige Studenten in Database ---")
            studenten = Student.execute_query("SELECT * FROM studenten", fetch=True)
            if not studenten:
                print("De database is nog leeg.")
            else:
                print(f"{'ID':<4} | {'Voornaam':<15} | {'Achternaam':<15} | {'Leeftijd':<5}")
                print("-" * 45)
                for s in studenten:
                    print(f"{s[0]:<4} | {s[1]:<15} | {s[2]:<15} | {s[3]:<5}")

        elif keuze == '3':
            try:
                s_id = int(input("Voer het ID in van de student die je wilt wijzigen: "))
                print("Voer de nieuwe gegevens in:")
                v_naam = input("Nieuwe voornaam: ")
                a_naam = input("Nieuwe achternaam: ")
                leeftijd = int(input("Nieuwe leeftijd: "))

                p = Persoon(v_naam, a_naam, leeftijd)
                s = Student(p, student_id=s_id)
                s.save()
            except ValueError as e:
                print(f"Fout: {e}")

        elif keuze == '4':
            print("Programma wordt afgesloten. Tot ziens!")
            exit()

        else:
            print("Ongeldige keuze, probeer het opnieuw.")

if __name__ == "__main__":
    main()