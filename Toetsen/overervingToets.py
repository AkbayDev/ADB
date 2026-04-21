from datetime import date

class ClubLid:
    def __init__(self, naam, geboortedatum):
        self.naam = naam
        self.geboortedatum = geboortedatum
    
    # Getters en setters voor naam en geboortedatum
    @property
    def naam(self):
        return self._naam
    
    @naam.setter
    def naam(self, value):
        if not value or not value.strip():
            raise ValueError("Naam mag niet leeg zijn.")
        self._naam = value.strip().capitalize()
        
    @property
    def geboortedatum(self):
        return self._geboortedatum
    
    @geboortedatum.setter
    def geboortedatum(self, value):
        if not isinstance(value, date):
            raise ValueError("Geboortedatum moet een datum zijn.")
        if value > date.today():
            raise ValueError("Geboortedatum mag niet in de toekomst zijn.")
        self._geboortedatum = value
        
    # Methodes om de leeftijd van lid en de premie te berekenen
    def leeftijd(self):
        today = date.today()
        age = today.year - self._geboortedatum.year
        if (today.month, today.day) < (self._geboortedatum.month, self._geboortedatum.day):
            age -= 1
        return age
    
    
    def premie(self):
        age = self.leeftijd()
        if age < 20:
            return 0
        else:
            premie = (age - 20) * 2
            return premie
        
class Speler(ClubLid):
    def __init__(self, naam, geboortedatum, aantalWins):
        super().__init__(naam, geboortedatum)
        self.aantalWins = aantalWins
    
    
    # Getters en setters voor aantal gewonnen wedstrijden
    @property
    def aantalWins(self):
        return self._aantalWins
    
    @aantalWins.setter
    def aantalWins(self, value):
        if not isinstance(value, int):
            raise ValueError("Aantal wins moet een integer zijn.")
        if value < 0:
            raise ValueError("Aantal wins mag niet negatief zijn.")
        self._aantalWins = value
        
    # overriding van de premie methode om rekening te houden met het aantal gewonnen wedstrijden    
    def premie(self):
        if self.leeftijd() >= 18:
            return super().premie() + self._aantalWins
        else:
            return 0
        
class Trainer(ClubLid):
    pass

class Team:
    def __init__(self, naam):
        self.naam = naam
        self._trainers = []
        self._spelers = []
    
    # Getters en setters voor naam, trainer en spelers
    @property
    def naam(self):
        return self._naam
    
    @naam.setter
    def naam(self, value):
        if not value or not value.strip():
            raise ValueError("Naam mag niet leeg zijn.")
        self._naam = value.strip().capitalize()
        
    @property
    def trainers(self):
        return self._trainers
    
    @property
    def spelers(self):
        return self._spelers
    
    #methode om spelers en trainers toe te voegen aan team.
    def voegSpelerToe(self, speler):
        if not isinstance(speler, Speler):
            raise ValueError("Alleen spelers kunnen aan een team worden toegevoegd.")
        self._spelers.append(speler)
        
    def voegTrainerToe(self, trainer: Trainer):
        if not isinstance(trainer, Trainer):
            raise ValueError("Alleen trainers kunnen aan een team worden toegevoegd.")
        self._trainers.append(trainer)
            
            
class BestuursLid(ClubLid):
    def __init__(self, naam, geboortedatum):
        super().__init__(naam, geboortedatum)
        self._teams = []
    
    # getters en setters voor teams
    @property
    def teams(self):
        return self._teams
    
    def voegTeamToe(self, team):
        if team not in self._teams:
            self._teams.append(team)
    
    #methode om de totale premies te berekenen
    def totaalPremies(self):
        leden = set()
        
        leden.add(self)
        
        for team in self._teams:
            for speler in team.spelers:
                leden.add(speler)
            for trainer in team.trainers:
                leden.add(trainer)
                
        totaal = sum(lid.premie() for lid in leden)
        return totaal