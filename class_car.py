class Car:
    def __init__(self):
        self.cars = []

    def add_car(self, brand: str, fuel_type: str, no_of_seater: int, mileage: int, price_per_hour: int):
        self.cars.append({'Brand': brand, 'Fuel_type': fuel_type, 'Seater': no_of_seater, 'Mileage': mileage, 'Price_per_hour': price_per_hour})

    def show_car_details(self):
        if not self.cars:
            print('No cars present to display')
        else:
            for car in self.cars:
                print(car)

    def rent_car(self, duration):
        if not self.cars:
            print('No cars present to display')
        else:
            for car in self.cars:
                print(f'Brand: {car['Brand']}  Fuel: {car['Fuel_type']}  Seater: {car['Seater']}  Rent price: {car['Price_per_hour'] * duration}')


