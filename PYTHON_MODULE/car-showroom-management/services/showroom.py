import json
import os
from models.car import Car


class Showroom:
    def __init__(self, data_file="data/cars.json"):
        self.cars = []
        self.data_file = data_file

    def add_car(self, car):
        """Add a new car to the inventory. Returns False if duplicate ID."""
        for existing in self.cars:
            if existing.car_id == car.car_id:
                return False
        self.cars.append(car)
        self.save_to_file()
        return True

    def view_all_cars(self):
        """Display all cars in the inventory."""
        if not self.cars:
            print("No cars in inventory.")
            return
        print(f"\n{'=' * 50}")
        print(f"TOTAL CARS: {len(self.cars)}")
        print(f"{'=' * 50}")
        for car in self.cars:
            car.display_info()
            print()

    def view_available_cars(self):
        """Display only cars that are available for sale."""
        available = [car for car in self.cars if car.is_available]
        if not available:
            print("No available cars.")
            return
        print(f"\n{'=' * 50}")
        print(f"AVAILABLE CARS: {len(available)}")
        print(f"{'=' * 50}")
        for car in available:
            car.display_info()
            print()

    def search_car(self, car_id):
        """Search for a car by ID. Returns Car object or None."""
        for car in self.cars:
            if car.car_id == car_id:
                return car
        return None

    def update_car(self, car_id):
        """Find a car by ID and update its details. Returns True if found."""
        car = self.search_car(car_id)
        if car is None:
            return False
        car.update_details()
        self.save_to_file()
        return True

    def remove_car(self, car_id):
        """Remove a car from inventory by ID. Returns True if removed."""
        for index, car in enumerate(self.cars):
            if car.car_id == car_id:
                self.cars.pop(index)
                self.save_to_file()
                return True
        return False

    def save_to_file(self):
        """Save all cars to the JSON data file."""
        data = [car.to_dict() for car in self.cars]
        directory = os.path.dirname(self.data_file)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        with open(self.data_file, "w") as file:
            json.dump(data, file, indent=4)

    def load_from_file(self):
        """Load cars from the JSON data file."""
        if not os.path.exists(self.data_file):
            print(f"Data file '{self.data_file}' not found. Starting with empty inventory.")
            return
        try:
            with open(self.data_file, "r") as file:
                content = file.read().strip()
                if not content:
                    print("Data file is empty. Starting with empty inventory.")
                    return
                data = json.loads(content)
                self.cars = [Car.from_dict(item) for item in data]
                print(f"Loaded {len(self.cars)} car record(s) from '{self.data_file}'.")
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading data file: {e}. Starting with empty inventory.")
            self.cars = []
