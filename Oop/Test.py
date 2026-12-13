print("hello")

class Car:

    wheels = 4  # Class variable

    def __init__(self, name, model):
        self.name = name
        self.model = model

    def display_info(self):
        print(f"Car: {self.name}, Model: {self.model}, wheels: {Car.wheels}")
Car.wheels = 9
# Create an instance of the Car class
my_car = Car("Toyota", "Camry")
my_car1 = Car("Honda", "Civic")
my_car.display_info()
my_car1.display_info()

print(my_car.wheels)  # Accessing class variable through instance