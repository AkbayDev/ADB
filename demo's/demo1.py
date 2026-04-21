class my_class():
    def __init__(self, name:str):
        self._name = name

    def get_name(self):
        return self._name
    
    def set_name(self, newName:str):
        self._name = newName

test = my_class("tim")
print(test.get_name())



print("hello "+ self._name)