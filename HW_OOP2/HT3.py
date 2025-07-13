# Создать родительский класс Pet, содержащий все общие методы классов
# Dog, Cat, Parrot.
# Унаследовать Dog, Cat, Parrot от класса Pet.
# Удалить в дочерних классах те методы, которые имеются у родительского класса.
# Создать объект каждого класса и вызвать все его методы.

class Pet:
    """
    Родительский класс Pet, его атрибуты и методы.
    """
    def __init__(self, name, age, master):
        self.name = name
        self.age = age
        self.master = master

    def run(self):
        print(f"{self.name} can run very fast.")

    def jump(self):
        print(f"{self.name} can jump very high.")

    def birthday(self):
        new_age = self.age+1
        print(f"Today is {self.name}'s birtday. He was {self.age}. Now he is {new_age}")

    def sleep(self):
        print(f"{self.name} sleeps 16 hours every day.")

class Dog(Pet):
    """
    Создание дочернего класса Dog из класса Pet.
    Перезапись существующий методов класса Pet.
    Создание уникального метода bark для класса Dog.
    """
    def __init__(self, name,age,master):
        super().__init__(name,age,master)

    def run(self):
        ...

    def jump(self):
        ...

    def birthday(self):
        ...

    def sleep(self):
        ...

    def bark(self):
        print(f"{self.name} can bark very loud.")

class Cat(Pet):
    """
    Создание дочернего класса Cat из класса Pet.
    Перезапись существующий методов класса Pet.
    Создание уникального метода meow для класса Cat.
    """
    def __init__(self, name, age, master):
        super().__init__(name, age, master)

    def run(self):
        ...

    def jump(self):
        ...

    def birthday(self):
        ...

    def sleep(self):
        ...

    def meow(self):
        print(f"When {self.name} is hungry he always says: Meow.")

class Parrot(Pet):
    """
    Создание дочернего класса Parrot из класса Pet.
    Перезапись существующий методов класса Pet.
    Создание уникального метода fly для класса Cat.
    """
    def __init__(self, name, age, master):
        super().__init__(name, age, master)

    def run(self):
        ...

    def jump(self):
        ...

    def birthday(self):
        ...

    def sleep(self):
        ...

    def fly(self):
        print(f"{self.name} can fly.")

if __name__ == "__main__":
    # Создание объектов для классов Dog,Cat,Parrot
    dog = Dog("Tisha", 4, "James")
    cat = Cat("Rich", 6, "Bobby")
    parrot = Parrot("Kesha", 3, "Josh")

    # Вызов всех методов для каждого класса
    dog.jump()
    dog.run()
    dog.sleep()
    dog.birthday()
    dog.bark()

    cat.jump()
    cat.run()
    cat.sleep()
    cat.birthday()
    cat.meow()

    parrot.jump()
    parrot.run()
    parrot.sleep()
    parrot.birthday()
    parrot.fly()





