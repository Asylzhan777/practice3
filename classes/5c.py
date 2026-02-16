class Car:
    def __init__(self, brand):
        self.brand = brand

car = Car("Toyota")
car.brand = "BMW"
print(car.brand)
