from Oef4 import Werknemer, Arbeider, Bediende, Kaderlid
from datetime import date

if __name__ == '__main__':
    werknemer1 = Werknemer('jan', date(1985,10,31))
    print(werknemer1)
    
    arbeider1 = Arbeider('piet', date(1990,5,20))
    arbeider1.aantalGewerkteUren = 16
    print(arbeider1.berekenMaaltijdcheques())
    print(arbeider1)
    
    kaderlid1 = Kaderlid('sarah', date(1975,3,15), 'BMW')
    print(kaderlid1)
    
    bediende1 = Bediende('lisa', date(1995,7,10))
    print(bediende1)