from .base_animal import BaseAnimal

class Duck(BaseAnimal):
    def __init__(self, name: str, age: int):
        super().__init__(name, age)
        self.species = "Duck"

    def speak(self):
        return "Quack!"

    def lay_egg(self):
        return f"{self.name} laid an egg."
