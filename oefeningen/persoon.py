class Persoon:
    def __init__(self, voornaam, achternaam, leeftijd):
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.leeftijd = leeftijd

    #gebruikt @property zodat je de waarde kan lezen. zo kan niemand dit aanpassen (encapsulatie)
    @property
    def voornaam(self):
        return self.__voornaam

    # hier is de validatie, stript verwijdert extra spaties aan het einde en begin, en capitalize maakt alle letters klein en maakt de eerste dan weer groot, en het word prive gemaakt door de __ vanonder
    @voornaam.setter
    def voornaam(self, waarde):
        if not waarde.strip():
            raise ValueError("Voornaam mag niet leeg zijn.")
        self.__voornaam = waarde.strip().capitalize()

    @property
    def achternaam(self):
        return self.__achternaam

    @achternaam.setter
    def achternaam(self, waarde):
        if not waarde.strip():
            raise ValueError("Achternaam mag niet leeg zijn.")
        self.__achternaam = waarde.strip().capitalize()

    @property
    def leeftijd(self):
        return self.__leeftijd

    @leeftijd.setter
    def leeftijd(self, waarde):
        if waarde <= 0:
            raise ValueError("Leeftijd kan niet 0 of lager zijn")
        self.__leeftijd = waarde
    
    def stel_voor(self):
        print(f"Hallo, ik ben {self.voornaam} {self.achternaam} en ik ben {self.leeftijd} jaar oud.")

    def is_meerderjarig(self):
        return self.leeftijd >= 18