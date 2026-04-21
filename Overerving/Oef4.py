from datetime import date

class Werknemer:
    def __init__(self, naam, geboortedatum):
        # We gebruiken de setter direct zodat validatie/kapitalisatie werkt
        self.naam = naam
        self._geboortedatum = geboortedatum
        self._aantalGewerkteDagen = 0
        
    # NAAM       
    @property
    def naam(self):
        return self._naam

    @naam.setter
    def naam(self, waarde):
        if not waarde or not waarde.strip():
            raise ValueError("Naam mag niet leeg zijn")
        self._naam = waarde.strip().capitalize()
    
    # GEBOORTEDATUM
    @property
    def geboortedatum(self):
        return self._geboortedatum
    
    @geboortedatum.setter
    def geboortedatum(self, waarde):
        self._geboortedatum = waarde
        
    # AANTAL GEWERKTE DAGEN
    @property
    def gewerkteDagen(self):
        return self._aantalGewerkteDagen
    
    @gewerkteDagen.setter
    def gewerkteDagen(self, waarde):
        self._aantalGewerkteDagen = waarde
        
    # MAALTIJDCHEQUES
    def berekenMaaltijdcheques(self):
        # Geen haakjes!
        return self.gewerkteDagen
    
    # UITVOER
    def __str__(self):
        # Geen haakjes!
        return f"{self.naam}: ({self.geboortedatum}, {self.gewerkteDagen} dagen)"
        
    
class Arbeider(Werknemer):
    def __init__(self, naam, geboortedatum):
        super().__init__(naam, geboortedatum)
        self._aantalGewerkteUren = 0
    
    @property
    def aantalGewerkteUren(self):
        return self._aantalGewerkteUren
    
    @aantalGewerkteUren.setter
    def aantalGewerkteUren(self, waarde):
        self._aantalGewerkteUren = waarde
        
    # Overschrijf gewerkteDagen property voor de berekening
    @property
    def gewerkteDagen(self):
        # Geen haakjes bij _aantalGewerkteUren
        return self._aantalGewerkteUren // 8

class Bediende(Werknemer):
    def __init__(self, naam, geboortedatum):
        super().__init__(naam, geboortedatum)

class Kaderlid(Werknemer):
    def __init__(self, naam, geboortedatum, typeWagen):
        super().__init__(naam, geboortedatum)
        self._typeWagen = typeWagen
        
    @property
    def typeWagen(self):
        return self._typeWagen
    
    @typeWagen.setter
    def typeWagen(self, waarde):
        self._typeWagen = waarde

    def __str__(self):
        return f"{super().__str__()} - Wagen: {self.typeWagen}"