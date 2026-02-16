class Animal:
    def eat(self):
        print("Eating")

class Bird(Animal):
    def fly(self):
        print("Flying")

b = Bird()
b.eat()
b.fly()
