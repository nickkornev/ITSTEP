# Сделайте класс Pet абстрактным, добавьте метод voice.
# Подумайте какой метод вам сделать абстрактным, т.е. что вам удобно будет переопределять.
# Проверьте, чтобы подклассы Dog, Cat, Parrot работали, т.е. вы могли создавать объекты.

from abc import ABC, abstractmethod

class Pet(ABC):
    """
    Создание абстрактного класса Pet и метода voice.
    Создание абстрактного метода reaction для каждого подкласса.
    """
    def __init__(self,name,animal_type):
        self.name = name
        self.animal_type = animal_type

    def voice(self):
        print(f"{self.animal_type} {self.name} is afraid of loud voices.")

    @abstractmethod
    def reaction(self):
        pass


class Dog(Pet):
    """
    Создание класса Dog из класса Pet.
    Переопределение метода reaction
    """
    def __init__(self,name,animal_type):
        super().__init__(name,animal_type)

    def reaction(self):
        print(f"He can run away.")

class Cat(Pet):
    """
        Создание класса Cat из класса Pet.
        Переопределение метода reaction
        """

    def __init__(self, name,animal_type):
        super().__init__(name,animal_type)

    def reaction(self):
        print(f"He can hide somewhere.")

class Parrot(Pet):
    """
        Создание класса Cat из класса Pet.
        Переопределение метода reaction
        """

    def __init__(self, name,animal_type):
        super().__init__(name,animal_type)

    def reaction(self):
        print(f"He can start flapping his wings.")

# Создание объектов для каждого подкласса
if __name__ == "__main__":
    dog = Dog("Tisha","Dog")
    cat = Cat("Rich","Cat")
    parrot = Parrot("Kesha","Parrot")

# Проверка работы методов
dog.voice()
dog.reaction()
cat.voice()
cat.reaction()
parrot.voice()
parrot.reaction()






