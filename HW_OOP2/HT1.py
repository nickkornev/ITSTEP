# Добавить классу Dog приватный атрибут - master.
# Создать метод get_master() который возвращает значение атрибута master.
from doctest import master

class Dog:
    """
    Создание класса Dog.
    Создание публичных атрибутов name и age.
    Создание приватного атрибута master.
    """
    def __init__(self, name,age,master):
        self.name = name
        self.age = age
        self.__master = master

# Метод для установки значения приватного атрибута
    def set_master(self,master):
        self.__master = master

# Метод для возврата значения приватного атрибута
    def get_master(self):
        print(self.__master)

# Создание объекта
if __name__ == "__main__":
    dog = Dog("Tisha", 4, "")
    dog.set_master("Max")
    dog.get_master()