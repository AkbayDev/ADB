from Oefening2 import Dier, Hond, Kat


if __name__ == "__main__":
    hond = Hond("Loick", 5)
    kat = Kat("Wadej", 3)

    print(hond.info())
    print(hond.maak_geluid())

    print(kat.info())
    print(kat.maak_geluid())
    
    