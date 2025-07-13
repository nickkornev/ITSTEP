# HT_2
# Создать три класса: Dog, Cat, Parrot. Атрибуты каждого класса: name, age, master.
# Каждый класс содержит
# конструктор и методы: run, jump, birthday(увеличивает age на 1), sleep.
# Класс Parrot имеет дополнительный метод fly, Cat - meow, Dog - bark.

class Dog:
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

    def bark(self):
        print(f"{self.name} can bark very loud.")

class Cat:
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
        print(f"Today is {self.name}'s birtday. He was {self.age}. Now he is {new_age}.")

    def sleep(self):
        print(f"{self.name} sleeps 10 hours every day.")

    def meow(self):
        print(f"When {self.name} is hungry he always says: Meow.")

class Parrot:
    def __init__(self, name, age, master):
        self.name = name
        self.age = age
        self.master = master

    def run(self):
        print(f"{self.name} can't run.")

    def jump(self):
        print(f"{self.name} can't jump.")

    def birthday(self):
        new_age = self.age+1
        print(f"Today is {self.name}'s birtday. He was {self.age}. Now he is {new_age}")

    def sleep(self):
        print(f"{self.name} sleeps 16 hours every day.")

    def fly(self):
        print(f"{self.name} can fly.")

if __name__ == "__main__":
    dog = Dog("Tisha", 4, "James")
    cat = Cat("Rich", 6, "Bobby")
    parrot = Parrot("Kesha", 3, "Josh")

print(dog.__dict__)
print(cat.__dict__)
print(parrot.__dict__)

dog.bark()
cat.meow()
parrot.fly()