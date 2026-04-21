import sqlite3

class Film:
    def __init__(self, id=None, titel="", regisseur="", speelduur=0):
        self.id = id
        self.titel = titel
        self.regisseur = regisseur
        self.speelduur = speelduur

    # --------------------  Getters & Setters --------------------
    
    #returned de titel
    @property
    def titel(self):
        return self._titel

    #checked, strip en capitalized de titel
    @titel.setter
    def titel(self, waarde):
        if not waarde or not waarde.strip():
            raise ValueError("Titel mag niet leeg zijn.")
        self._titel = waarde.strip().capitalize()

    #returned de regisseur
    @property
    def regisseur(self):
        return self._regisseur

    #checked, stript en capitalized de naam
    @regisseur.setter
    def regisseur(self, waarde):
        if not waarde or not waarde.strip():
            raise ValueError("Regisseursnaam mag niet leeg zijn.")
        self._regisseur = waarde.strip().capitalize()

    #returned de speelduur
    @property
    def speelduur(self):
        return self._speelduur

    #checked de duur of het een int is en of het groter is dan dan 0
    @speelduur.setter
    def speelduur(self, waarde):
        if not isinstance(waarde, int):
            raise ValueError(f"Speelduur moet een getal zijn")
        if waarde <= 0:
            raise ValueError("Speelduur moet groter dan 0 zijn.")
        self._speelduur = waarde

    #returned info van een film object
    def __str__(self):
        return f"'{self.titel}' is een film van {self.speelduur} minuten van de regisseur {self.regisseur}"


    # -------------------- Database Gedeelte --------------------

    #functie om database connectie te maken en query's uit te voeren
    #static method omdat het geen self waarde nodig heeft
    @staticmethod
    def execute_query(query, params=(), fetch=False):
        with sqlite3.connect('filmcollectie.db') as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            if fetch:
                return cursor.fetchall()
            conn.commit()


    #functie om tabel te maken als deze nog niet bestaat
    #cls verwijst zoals self, met 1 groot verschil, self verwijst binnen de class, cls naar de class zelf
    @classmethod
    def create_table(cls):
        query = """CREATE TABLE IF NOT EXISTS films (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    titel TEXT NOT NULL,
                    regisseur TEXT NOT NULL,
                    speelduur INTEGER NOT NULL)"""
        cls.execute_query(query)


    #functie om een film te saven of updaten
    def save(self):
        if self.id is None:
            query = "INSERT INTO films (titel, regisseur, speelduur) VALUES (?, ?, ?)"
            self.execute_query(query, (self.titel, self.regisseur, self.speelduur))
            print(f"Film '{self.titel}' toegevoegd aan database.")
        else:
            query = "UPDATE films SET titel=?, regisseur=?, speelduur=? WHERE id=?"
            self.execute_query(query, (self.titel, self.regisseur, self.speelduur, self.id))
            print(f"Film '{self.titel}' bijgewerkt in database.")


    #functie om film te verwijderen met check of het id bestaat
    def delete(self):
        if self.id is None:
            print("Kan geen film verwijderen zonder ID.")
            return
        query = "DELETE FROM films WHERE id = ?"
        self.execute_query(query, (self.id,))
        print(f"Film '{self.titel}' is verwijderd.")

    #functie om alles op te halen
    @classmethod
    def get_all(cls):
        query = "SELECT id, titel, regisseur, speelduur FROM films"
        rows = cls.execute_query(query, fetch=True)
        # Maakt een lijst van Film-objecten van de database rijen
        return [cls(id=row[0], titel=row[1], regisseur=row[2], speelduur=row[3]) for row in rows]

# -------------------- testprogramma --------------------

def toon_menu():
    print("\n--- Filmbeheer Systeem ---")
    print("1. Toon alle films")
    print("2. Nieuwe film toevoegen")
    print("3. Film verwijderen (op ID)")
    print("4. Speelduur van film aanpassen")
    print("Q. Stoppen")
    return input("Maak een keuze: ").strip().upper()

def main():
    Film.create_table()
    
    while True:
        keuze = toon_menu()

        if keuze == '1':
            print("\n--- Huidige Collectie ---")
            films = Film.get_all()
            if not films:
                print("De collectie is momenteel leeg.")
            for f in films:
                print(f)

        elif keuze == '2':
            try:
                titel = input("Titel: ")
                regisseur = input("Regisseur: ")
                duur = int(input("Speelduur (minuten): "))
                nieuwe_film = Film(None, titel, regisseur, duur)
                nieuwe_film.save()
                print(f"Succes: '{titel}' is toegevoegd.")
            except ValueError as e:
                print(f"Fout bij invoer: {e}")

        elif keuze == '3':
            try:
                id_te_verwijderen = int(input("Voer het ID in van de film die je wilt verwijderen: "))
                Film.delete(id_te_verwijderen)
                print(f"Film met ID {id_te_verwijderen} is verwijderd.")
            except ValueError:
                print("Fout: Voer een geldig nummer in voor het ID.")

        elif keuze == '4':
            try:
                films = Film.get_all()
                if not films:
                    print("Geen films om aan te passen.")
                    continue
                
                id_aanpassen = int(input("ID van de film om te wijzigen: "))
                nieuwe_duur = int(input("Nieuwe speelduur: "))
                
                # Zoek de film in de huidige lijst om object-validatie te gebruiken
                film_gevonden = next((f for f in films if f.id == id_aanpassen), None)
                
                if film_gevonden:
                    film_gevonden.speelduur = nieuwe_duur
                    film_gevonden.save()
                    print(f"Speelduur van '{film_gevonden.titel}' succesvol aangepast.")
                else:
                    print(f"Film met ID {id_aanpassen} niet gevonden.")
            except ValueError as e:
                print(f"Fout: {e}")

        elif keuze == 'Q':
            print("\nProgramma wordt afgesloten. Tot ziens!")
            break
        else:
            print("\nOngeldige keuze, probeer het opnieuw.")

if __name__ == "__main__":
    main()