class Bike:
    def __init__(self):
        self.bikes = []

    def add_bike(self, brand: str, fuel_type: str, mileage: int, price_per_hour: int):
        self.bikes.append({'brand': brand, 'fuel_type': fuel_type, 'mileage': mileage, 'price_per_hour': price_per_hour})


    def show_bike_details(self):
        for bike in self.bikes:
            # print(bike)
            print(f'Bike brand: {bike['brand']}  Fuel Type: {bike['fuel_type']}  Price/Hour: {bike['price_per_hour']}')

