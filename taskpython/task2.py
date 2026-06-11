from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass
class Car(Vehicle):
    def start_engine(self):
        print("Car Started")

    def stop_engine(self):
        print("Car Stopped")

    def fuel_type(self):
        print("Car uses Petrol")
class Bike(Vehicle):
    def start_engine(self):
        print("Bike started")
    def stop_engine(self):
        print("Bike stopped")
    def fuel_type(self):
        print("Bike uses Diesel")
class Tesla(Vehicle):
    def start_engine(self):
        print("Tesla started")
    def stop_engine(self):
        print("Tesla stopped")
    def fuel_type(self):
        print("Tesla uses Electricity")

car = Car()
bike = Bike()
tesla = Tesla()

print("Car:")
car.start_engine()
car.stop_engine()
car.fuel_type()

print("/nBike:")
bike.start_engine()
bike.stop_engine()
bike.fuel_type()

print("/nTesla:")
tesla.start_engine()
tesla.stop_engine()
tesla.fuel_type()


