class Persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self._leeftijd = leeftijd

    @property
    def naam(self):
        return self.__naam

    @naam.setter
    def naam(self, waarde):
        if not waarde.strip():
            raise ValueError("Naam mag niet leeg zijn.")
        self.__naam = waarde.strip().capitalize()
        
    def minderjarig(self):
        return self._leeftijd < 18
    
    
    
    
class Student(Persoon):
    def __init__(self, naam, leeftijd):
        super().__init__(naam, leeftijd)
        
    def minderjarig(self):
        return self._leeftijd < 12
        
        
        

if __name__ == "__main__":
    
    persoon = Persoon("   jan   ", 16)
    print(persoon.naam)
    print(persoon.minderjarig())
    
    student = Student("   pan   ", 16)
    print(student.naam)
    print(student.minderjarig())
    
    