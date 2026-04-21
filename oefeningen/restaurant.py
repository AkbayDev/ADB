class Dish():
    def __init__(self, name:str, price:float):
        self._name = name
        self._price = price

    def get_name(self):
        return self._name
    
    def set_name(self, newName:str):
        self._name = newName

    def get_price(self):
        return self._price
    
    def set_price(self, newPrice:float):
        self._price = newPrice


class Bill():
    def __init__(self):
        self._dishes = []

    def get_dishes(self):
        return self._dishes

    def add_dish(self, newDish: Dish):
        self.get_dishes().append(newDish)

    def total(self):
        total = 0
        for dish in self._dishes:
            total += dish.get_price()
        return total


    def receipt(self):
        print(f"the total price is {self.total()} euro")

class Table():
    def __init__(self, table_id: int):
        self.table_id = table_id
        self.bill = Bill()


pizza = Dish("pizza", 15)
pasta = Dish("pasta", 24)
puni = Dish("puni", 69)
knig = Dish("knig",2)
cola = Dish("cola",3)

table1 = Table(1)
table2 = Table(2)
table2 = Table(3)

table1.bill.add_dish(pizza)
table1.bill.add_dish(puni)
table1.bill.add_dish(knig)

table2.bill.add_dish(cola)
table2.bill.add_dish(pasta)

table1.bill.receipt()
table2.bill.receipt()
