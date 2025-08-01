class Vehicle:
    vehicle_type = "Vehicle"  

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self._mileage = 0  

    def drive(self, distance):
            self._mileage += distance

    def get_info(self):
        return f"{self.year} {self.make} {self.model} — Mileage: {self._mileage}"

    def __str__(self):
        return self.get_info()

    @classmethod
    def from_string(cls, info_str):
        make, model, year = info_str.split('-')
        return cls(make, model, int(year))


class Car(Vehicle):
    vehicle_type = "Car"

    def __init__(self, make, model, year, fuel_capacity):
        super().__init__(make, model, year)
        self.fuel_capacity = fuel_capacity

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info} | Fuel Capacity: {self.fuel_capacity}L"


class ElectricScooter(Vehicle):
    vehicle_type = "Electric Scooter"

    def __init__(self, make, model, year, battery_percentage):
        super().__init__(make, model, year)
        self.battery_percentage = battery_percentage

    def drive(self, distance):
        if distance > 0:
            battery_usage = distance * 0.5  
            self._mileage += distance
            self.battery_percentage -= battery_usage
            if self.battery_percentage < 0:
                self.battery_percentage = 0

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info} | Battery: {self.battery_percentage:.1f}%"

    @staticmethod
    def is_charging_required(battery_percentage):
        return battery_percentage < 20

def print_vehicle_report(vehicles):
    for vehicle in vehicles:
        print(vehicle.get_info())
