from class_car import Car
from class_bike import Bike


class Vehicle_rental_app:
    is_singleton = False

    def __init__(self):
        if not Vehicle_rental_app.is_singleton: 
            Vehicle_rental_app.is_singleton = True
        else:
            raise RuntimeError('Only single object can be created')
        
        self.bik = Bike()
        self.cr = Car()
    
    def add_vehicle(self):
        veh = input('Enter the type of vehicle to add 1. Bike 2. Car: ')
        veh = veh.strip().lower()

        if veh == 'car':
            self.cr.add_car(input('Enter the brand: '), input('Enter the fuel type: '), int(input('Enter the no of seater: ')), int(input('Enter the mileage: ')), int(input('Enter the price per hour: ')))
        elif veh == 'bike':
            self.bik.add_bike(input('Enter the brand: '), input('Enter the fuel type: '), int(input('Enter the mileage: ')), int(input('Enter the price per hour: ')))

    def show_vehicles(self):
        veh = input('Enter the type of vehicle to display the details 1. Bike 2. Car: ')
        veh = veh.strip().lower()

        if veh == 'car':
            self.cr.show_car_details()
        elif veh == 'bike':
            self.bik.show_bike_details()

    def rent_vehicle(self):
        veh = input('Enter the type of vehicle to display the rent 1. Bike 2. Car: ')
        veh = veh.strip().lower()
        duration = int(input('Enter the duration of the rent: '))

        if veh == 'car':
            self.cr.rent_car(duration)
        elif veh == 'bike':
            self.bik.rent_bike(duration)


obj = Vehicle_rental_app()
obj.add_vehicle()

obj.add_vehicle()
obj.add_vehicle()
obj.add_vehicle()

obj.show_vehicles()
obj.show_vehicles()

obj.rent_vehicle()
obj.rent_vehicle()

