# Добавьте в класс Porsche метод, который считает пробег,
# а также выводит пробег и сколько за сегодня проехал порш.
# Создайте 1 порш и 2 раза вызовите метод

# class Porsche:
#
#     def __init__(self, model, year, color, mileage):
#         self.model = model
#         self.year = year
#         self.color = color
#         self.mileage = mileage
#
#     def odometer(self):
#         print(f"This car has {self.mileage} km on it.")
#
#     def odometer_increment(self, trip):
#         new_mileage = self.mileage + trip
#         print(f'This car has {new_mileage} km on it.\n'
#               f'This car has driven {trip} km today.')
#
# if __name__ == '__main__':
#     car = Porsche("Cayenne", 2019, "black", 2350)
#     print(car.model,car.year,car.color)
#     car.odometer()
#     car.odometer_increment(100)


# Расширьте в классе Person метод, который считает год рождения:
# добавьте вывод, что человек пойдет в армию в таком-то году,
# если это мужчина допризывного возраста.
# Считается, что в армию забирают с 18 лет
# Создайте Васю допризывного возрата и Катю. Вызовите для каждого объекта этот метод.

# year = 2025
#
# class Person:
#
#     def __init__(self, name, birth, sex):
#         self.name = name
#         self.birth = birth
#         self.sex = sex
#
#     def conscription(self):
#         age = year - self.birth
#         if age >= 18 and self.sex == "male":
#             print(f"{self.name} is subject to military conscription.")
#         else:
#             print(f"{self.name} is not subject to military conscription.")
#
# if __name__ == '__main__':
#     vasya = Person("Vasya", 2000, "male")
#     katya = Person("Katya", 2000, "female")
#     print(vasya.__dict__)
#     print(katya.__dict__)
#     vasya.conscription()
#     katya.conscription()


# Создать класс Dog.
# Класс имеет четыре
# атрибута: height, weight, name, age.
# Класс имеет три метода: jump, run, bark.
# Каждый метод выводит сообщение на экран.
# Создать объект класса Dog, вызвать все методы
# объекта и вывести на экран все его атрибуты.

# class Dog:
#     def __init__(self, height, weight, name, age):
#         self.height = height
#         self.weight = weight
#         self.name = name
#         self.age = age
#
#     def jump (self):
#         print(f'{self.name} is jumping!')
#
#     def run (self):
#         print(f'{self.name} is running!')
#
#     def bark(self):
#         print(f'{self.name} is barking!')
#
# if __name__ == '__main__':
#     dog = Dog(100,25,'Bobby',4)
#     print(dog.__dict__)
#     dog.jump()
#     dog.run()
#     dog.bark()

# Добавить в класс Dog метод change_name. Метод
# принимает на вход новое имя и меняет атрибут имени у
# объекта. Создать один объект класса. Вывести имя.
# Вызвать метод change_name. Вывести имя.

# class Dog:
#     def __init__(self, height, weight, name, age):
#         self.height = height
#         self.weight = weight
#         self.name = name
#         self.age = age
#
#     def change_name(self):
#         new_name = input("Enter a new dog's name: ")
#         self.name = new_name
#         return new_name
#
# if __name__ == '__main__':
#     dog = Dog(100, 25, 'Bobby', 4)
#     print(f"Dog's name is {dog.name}")
#     dog.change_name()
#     print(f"Dog's name is {dog.name}")
#     print(dog.__dict__)