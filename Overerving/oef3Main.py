from Oefening3 import Rekening, Spaarrekening, Zichtrekening

def toon_menu():
    print("\n--- Bank Menu ---")
    print("1. Saldo bekijken")
    print("2. Geld storten")
    print("3. Geld afhalen")
    print("4. Rente toepassen (enkel Spaarrekening)")
    print("5. Wissel van rekening")
    print("0. Afsluiten")
    return input("Maak een keuze: ")

def main():
    # We maken de accounts aan zoals in je voorbeeld
    accounts = {
        "1": Spaarrekening("Jan Modaal", 1000.0, 0.05),
        "2": Zichtrekening("An De Backer", 100.0, -200.0)
    }

    print("Welkom bij de bank!")
    
    while True:
        print("\nBeschikbare rekeningen:")
        print("1. Spaarrekening (Jan Modaal)")
        print("2. Zichtrekening (An De Backer)")
        keuze_acc = input("Kies een rekening (of '0' om te stoppen): ")

        if keuze_acc == "0":
            break
        
        if keuze_acc in accounts:
            actieve_rekening = accounts[keuze_acc]
            
            # Sub-menu voor de gekozen rekening
            while True:
                print(f"\n--- Bezig op rekening van: {actieve_rekening.houder} ---")
                keuze = toon_menu()

                if keuze == "1":
                    actieve_rekening.toon_saldo()
                
                elif keuze == "2":
                    bedrag = float(input("Hoeveel wilt u storten? "))
                    actieve_rekening.storten(bedrag)
                
                elif keuze == "3":
                    bedrag = float(input("Hoeveel wilt u afhalen? "))
                    actieve_rekening.afhalen(bedrag)
                
                elif keuze == "4":
                    # Check of de methode bestaat (specifiek voor Spaarrekening)
                    if isinstance(actieve_rekening, Spaarrekening):
                        actieve_rekening.pas_rente_toe()
                    else:
                        print("Fout: Deze rekening heeft geen rente-optie.")
                
                elif keuze == "5":
                    break # Terug naar het hoofdmenu om rekening te wisselen
                
                elif keuze == "0":
                    print("Bedankt en tot ziens!")
                    return # Sluit het hele programma af
                
                else:
                    print("Ongeldige keuze, probeer opnieuw.")
        else:
            print("Ongeldige rekeningkeuze.")

if __name__ == "__main__":
    main()