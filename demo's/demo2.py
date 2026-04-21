import sqlite3

class TestDB:
    def __init__(self):
        print("Database Manager Initialized")

    def executeQuery(self, sqlQuery: str, params=(), fetch=False):
        conn = sqlite3.connect("test.db")
        try:
            c = conn.cursor()
            c.execute(sqlQuery, params)
            result = c.fetchall() if fetch else None
            conn.commit()
            return result
        finally:
            conn.close()

    def init_dba(self):
        self.executeQuery("""CREATE TABLE IF NOT EXISTS genres(
                            id INTEGER PRIMARY KEY,
                            naam TEXT NOT NULL,
                            omschrijving TEXT)""")
        
        self.executeQuery("""CREATE TABLE IF NOT EXISTS leden(
                            id INTEGER PRIMARY KEY,
                            Voornaam TEXT NOT NULL,
                            Famillienaam TEXT NOT NULL,
                            Straat TEXT,
                            Huisnummer INTEGER,
                            Postcode INTEGER,
                            Gemeente TEXT,
                            TelefoonNummer TEXT,
                            LidSinds DATE)""")
        
        self.executeQuery("""CREATE TABLE IF NOT EXISTS boeken(
                            id INTEGER PRIMARY KEY,
                            Titel TEXT NOT NULL,
                            Omschrijving TEXT)""")

    def addGenre(self, naam: str, omschrijving: str):
        self.executeQuery("INSERT INTO genres (naam, omschrijving) VALUES (?,?)", (naam, omschrijving))

    def addBoek(self, Titel: str, Omschrijving: str):
         self.executeQuery("INSERT INTO boeken (Titel, Omschrijving) VALUES (?,?)", (Titel, Omschrijving))

    def addLid(self, Voornaam: str, Famillienaam: str, Straat: str, Huisnummer: int, Postcode: int, Gemeente: str, TelefoonNummer: str, LidSinds: str):
        self.executeQuery("INSERT INTO leden (Voornaam, Famillienaam, Straat, Huisnummer, Postcode, Gemeente, TelefoonNummer, LidSinds) VALUES (?,?,?,?,?,?,?,?)", 
                          (Voornaam, Famillienaam, Straat, Huisnummer, Postcode, Gemeente, TelefoonNummer, LidSinds))

    def deleteLid(self, id: int):
         self.executeQuery("DELETE FROM leden WHERE id=?", (id,))

    def deleteGenre(self, gid: int):
         self.executeQuery("DELETE FROM genres WHERE id=?", (gid,))

    def selectGenre(self):
        return self.executeQuery("SELECT * FROM genres", fetch=True)
    
    def selectLid(self):
        return self.executeQuery("SELECT * FROM leden", fetch=True)
    
    def updateLid(self, newStraat: str, newHuisNummer: int, newPostcode: int, newGSM: int, LID: int):
         self.executeQuery("UPDATE leden SET Straat=?, Huisnummer=?, Postcode=?, TelefoonNummer=? WHERE id=?", (newStraat, newHuisNummer, newPostcode, newGSM, LID))
    
    def updateGenre(self, newDesc: str, gNaam: str):
         self.executeQuery("UPDATE genres SET omschrijving=? WHERE naam=?", (newDesc, gNaam))


if __name__ == '__main__':
    test = TestDB()
    test.init_dba()

    # --- Genres ---
    if input("\nWil je een nieuw genre maken? y/n: ").lower() == 'y':
        genre = input("Geef genre naam: ")
        desc = input("Geef omschrijving: ")
        test.addGenre(genre, desc)

    # --- Boeken ---
    if input("\nWil je een nieuw boek toevoegen? y/n: ").lower() == "y":
         titel = input("Geef titel: ")
         omschrijving = input("Geef omschrijving: ")
         test.addBoek(titel, omschrijving)

    # --- Leden ---
    if input("\nWil je een nieuw lid aanmaken? y/n: ").lower() == "y":
        vnm = input("Voornaam: ")
        fnm = input("Famillienaam: ")
        straat = input("Straat: ")
        hn = int(input("Huisnummer: "))
        post = int(input("Postcode: "))
        gem = input("Gemeente: ")
        tn = input("Telefoonnummer: ")
        ls = input("Lid sinds (YYYY-MM-DD): ")
        test.addLid(vnm, fnm, straat, hn, post, gem, tn, ls)

    # --- Deletion ---
    if input("\nWil je een lid verwijderen? y/n: ").lower() == "y":
        target_id = int(input("Welk lid ID: "))
        test.deleteLid(target_id)

    # --- Output Results ---
    print("\n--- Alle Genres ---")
    print(test.selectGenre())
    
    print("\n--- Alle Leden ---")
    print(test.selectLid())

    # Example updates (hardcoded for now)
    test.updateLid("UpdateStraat", 99, 1000, 12345678, 1)