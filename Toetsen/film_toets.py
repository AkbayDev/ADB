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

def voer_test_uit():
    print("\n--- START TESTPROGRAMMA ---\n")

    # 1. Tabel aanmaken
    Film.create_table()
    print("\nStap 1: Tabel gecontroleerd/aangemaakt.\n")

    # 2 & 3. Films toevoegen
    film1 = Film(None, "Inception", "Christopher Nolan", 148)
    film1.save()

    film2 = Film(None, "The Matrix", "Lana Wachowski", 136)
    film3 = Film(None, "Pulp Fiction", "Quentin Tarantino", 154)
    film4 = Film(None, "The Godfather", "Francis Ford Coppola", 175)
    
    film2.save()
    film3.save()
    film4.save()
    print("\nStap 2 & 3: Films toegevoegd.\n")

    # 4. Alle films tonen
    print("\nStap 4: Huidige lijst met alle films:")
    alle_films = Film.get_all()
    for f in alle_films:
        print(f) # Roept nu correct de __str__ return aan
    print("-" * 30)

    # 5. Wijzig de speelduur
    if alle_films:
        film_om_te_wijzigen = alle_films[0]
        nieuwe_duur = 160
        print(f"\nStap 5: Speelduur van '{film_om_te_wijzigen.titel}' wijzigen naar {nieuwe_duur} min.")
        film_om_te_wijzigen.speelduur = nieuwe_duur # Gebruikt de setter
        film_om_te_wijzigen.save() 

    # 6. Weer alle films tonen
    print("\nStap 6: Lijst na wijziging speelduur:")
    voorraad_na_update = Film.get_all()
    for f in voorraad_na_update:
        print(f)
    print("-" * 30)

    # 7. Verwijder 1 film
    if len(voorraad_na_update) > 1:
        film_te_verwijderen = voorraad_na_update[1]
        print(f"\nStap 7: Film '{film_te_verwijderen.titel}' verwijderen.")
        film_te_verwijderen.delete()

    # 8. Toon eindresultaat
    print("\nStap 8: Eindresultaat na verwijdering:")
    eind_lijst = Film.get_all()
    if not eind_lijst:
        print("De database is leeg.")
    else:
        for f in eind_lijst:
            print(f)

    print("\n--- TEST VOLTOOID ---\n")

if __name__ == "__main__":
    voer_test_uit()