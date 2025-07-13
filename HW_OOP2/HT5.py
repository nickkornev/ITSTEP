# Добавьте в класс Pet дескриптор, чтобы нельзя было задать отрицательный возраст или 0.

class Pet:
    """
    Создание класса Pet, определение его атрибутов.
    Создание уникального атрибута _age.
    """
    def __init__(self, name, age):
        self.name = name
        self._age = age

# Создание дескриптора для проверки возраста
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, years):
        if years <=0:
            raise ValueError("Age cannot be negative")
        self._age = years

# Проверка работы дескриптора
if __name__ == "__main__":
    dog = Pet("Tisha", 4)
    dog.age = 0
