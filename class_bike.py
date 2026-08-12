class Bike:
    def __init__(self):
        self.bikes = {}

    def add_bike(self, brand, fuel_type, mileage, price_per_hour):
        self.bikes.update({'brand': self.brand, 'fuel_type': self.fuel_type, 'mileage': self.mileage, 'price_per_hour': self.price_per_hour})


    def show_bike_details(self):
        for bike in self.bikes:
            print(f'Bike brand: {bike['brand']}  Fuel Type: {bike['fuel_type']}  Price/Hour: {bike['price_per_hour']}')


