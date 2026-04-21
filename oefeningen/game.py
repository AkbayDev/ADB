import random

class Person():
    def __init__(self, id:int):
        self._id = id
        self._score = 0
    
class Dice():
    def __init__(self,sides:int=6):
        self.sides = sides

    def roll(self):
        return random.randint(1,self.sides)
    
class Game():
    def __init__(self):
        self.dice = Dice()
        self.player = Person()
    
    def play(self):
        while self.player.score() != 10:
            input(f"Score: {self.player.score}. Enter the roll your dice.")
            self.player.score += self.dice.roll()
            if self.player.score() > 10:
                