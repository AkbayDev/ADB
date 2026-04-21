from datetime import date
# We importeren jouw klassen uit het bestand sportclub.py
from overervingToets import Speler, Trainer, Team, BestuursLid

def main():
    print("--- START VAN DE SPORTCLUB TEST ---\n")
    
    # Speler 1: Ouder dan 20 (bijv. 26 jaar) met 5 gewonnen matchen.
    # Verwachte premie: (26 - 20) * 2 = 12 euro basis + 5 euro winstbonus = 17 euro
    speler1 = Speler("Jan", date(2000, 1, 1), 5)
    
    # Speler 2: Tussen 18 en 20 jaar (bijv. 19 jaar) met 3 gewonnen matchen.
    # Verwachte premie: 0 euro basis (want < 20) + 3 euro winstbonus (want >= 18) = 3 euro
    speler2 = Speler("Piet", date(2007, 1, 1), 3)
    
    # Speler 3: Jonger dan 18 jaar (bijv. 16 jaar) met 10 gewonnen matchen.
    # Verwachte premie: 0 euro basis + 0 euro winstbonus (want < 18) = 0 euro
    speler3 = Speler("Joris", date(2010, 1, 1), 10)
    
    # Trainer: 46 jaar oud.
    # Verwachte premie: (46 - 20) * 2 = 52 euro
    trainer1 = Trainer("Geert", date(1980, 5, 15))
    
    # Bestuurslid: 56 jaar oud.
    # Verwachte premie: (56 - 20) * 2 = 72 euro
    bestuurslid = BestuursLid("Mia", date(1970, 8, 20))

    # Test prints voor individuele premies
    print("Individuele premies:")
    print(f" - {speler1.naam} (Speler, 26j): {speler1.premie()} euro")
    print(f" - {speler2.naam} (Speler, 19j): {speler2.premie()} euro")
    print(f" - {speler3.naam} (Speler, 16j): {speler3.premie()} euro")
    print(f" - {trainer1.naam} (Trainer, 46j): {trainer1.premie()} euro")
    print(f" - {bestuurslid.naam} (Bestuurslid, 56j): {bestuurslid.premie()} euro\n")

    # 2. Teams aanmaken en leden toevoegen
    team_a = Team("De Tijgers")
    team_a.voegSpelerToe(speler1)
    team_a.voegSpelerToe(speler2)
    team_a.voegTrainerToe(trainer1)

    team_b = Team("De Leeuwen")
    team_b.voegSpelerToe(speler2) # Piet speelt in twee teams! (Om de 'set' dubbeltelling test te doen)
    team_b.voegSpelerToe(speler3)
    team_b.voegTrainerToe(trainer1) # Geert traint ook twee teams!

    # 3. Teams toevoegen aan het bestuurslid
    bestuurslid.voegTeamToe(team_a)
    bestuurslid.voegTeamToe(team_b)

    totaal = bestuurslid.totaalPremies()
    
    print("--- TEAMS EN TOTALE KOSTEN ---")
    print(f"Bestuurslid {bestuurslid.naam} beheert {len(bestuurslid.teams)} teams.")
    print(f"Totale uit te keren premies voor de club: {totaal} euro")

if __name__ == "__main__":
    main()