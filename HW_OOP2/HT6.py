# Добавьте в класс Pet валидацию, чтобы у питомца было имя и хозяин.

class NonName:
    def __get__(self, instance, owner):
        return instance.__dict__[self.name]

    def __set__(self,instance,value):
        if len(value) != 0:
            raise ValueError("Object should have name or master.")
        instance.__dict__[self.name] = value

    def __set_name__(self, owner,name):
        self.name = name

class Pet:
    name = NonName()
    master = NonName()

    def __init__(self,name,age,master):
        self.name = name
        self.age = age
        self.master = master

if __name__ == "__main__":
    dog = Pet("Tisha", 4, "Josh")
    print(dog.__dict__)
    dog.name = ""
    dog.master = ""


