class Dier():
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def maak_geluid(self):
        return "Het dier maakt een geluid."
    
    def info(self):
        return f"{self.naam} is {self.leeftijd} jaar oud."
    
class Hond(Dier):
    def __init__(self, naam, leeftijd):
        super().__init__(naam, leeftijd)

    def maak_geluid(self):
        return "Woef!"
    
class Kat(Dier):
    def __init__(self, naam, leeftijd):
        super().__init__(naam, leeftijd)

    def maak_geluid(self):
        return "Miaaw!"
    
