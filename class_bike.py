class Bike:
    def __init__(self):
        self.bikes = []

    def add_bike(self, brand: str, fuel_type: str, mileage: int, price_per_hour: int):
        self.bikes.append({'Brand': brand, 'Fuel_type': fuel_type, 'Mileage': mileage, 'Price_per_hour': price_per_hour})


    def show_bike_details(self):
        if not self.bikes:
            print('No bikes present to display')
        else:
            for bike in self.bikes:
                print(bike)

    def rent_bike(self, duration):
        if not self.bikes:
            print('No bikes present to display')
        else:
            for bike in self.bikes:
                print(f'Bike brand: {bike['Brand']}  Fuel Type: {bike['Fuel_type']}  Rent price: {bike['Price_per_hour'] * duration}')