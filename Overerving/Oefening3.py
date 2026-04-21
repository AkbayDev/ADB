class Rekening:
    def __init__(self, houder, saldo=0.0):
        self.houder = houder
        self.saldo = saldo

    def storten(self, bedrag):
        if bedrag > 0:
            self.saldo += bedrag
            print(f"STORTING: €{bedrag:.2f} bijgeschreven voor {self.houder}.")
        else:
            print("FOUT: Stortingsbedrag moet positief zijn.")

    def afhalen(self, bedrag):
        # Basisregel: je mag niet onder nul gaan
        if 0 < bedrag <= self.saldo:
            self.saldo -= bedrag
            print(f"AFHALING: €{bedrag:.2f} afgehaald door {self.houder}.")
        else:
            print(f"FOUT: Onvoldoende saldo voor {self.houder} (€{self.saldo:.2f}).")

    def toon_saldo(self):
        print(f"SALDO [{self.houder}]: €{self.saldo:.2f}")


class Spaarrekening(Rekening):
    def __init__(self, houder, saldo=0.0, rentevoet=0.02):
        # Gebruik de eigenschappen van de basisklasse
        super().__init__(houder, saldo)
        self.rentevoet = rentevoet

    def pas_rente_toe(self):
        rente_bedrag = self.saldo * self.rentevoet
        self.saldo += rente_bedrag
        print(f"RENTE: €{rente_bedrag:.2f} toegevoegd (Voet: {self.rentevoet*100}%).")


class Zichtrekening(Rekening):
    def __init__(self, houder, saldo=0.0, limiet=-500.0):
        super().__init__(houder, saldo)
        self.limiet = limiet

    # We overschrijven de afhaal-methode om de limiet te gebruiken
    def afhalen(self, bedrag):
        if bedrag > 0 and (self.saldo - bedrag) >= self.limiet:
            self.saldo -= bedrag
            print(f"AFHALING: €{bedrag:.2f} afgehaald (Zichtrekening {self.houder}).")
        else:
            print(f"FOUT: Limiet van €{self.limiet} bereikt voor {self.houder}!")