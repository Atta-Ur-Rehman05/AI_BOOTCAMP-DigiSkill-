class Car:
    def __init__(self, car_id, brand, model, year, color, price):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.price = price
        self.is_available = True

    def display_info(self):
        status = "Available" if self.is_available else "Sold"
        print("=" * 40)
        print(f"Car ID     : {self.car_id}")
        print(f"Brand      : {self.brand}")
        print(f"Model      : {self.model}")
        print(f"Year       : {self.year}")
        print(f"Color      : {self.color}")
        print(f"Price      : ${self.price:,.2f}")
        print(f"Status     : {status}")
        print("=" * 40)

    def update_price(self, new_price):
        if new_price <= 0:
            print("Error: Price must be greater than zero.")
            return False
        self.price = new_price
        print(f"Price updated successfully to ${new_price:,.2f}.")
        return True

    def update_details(self):
        print(f"\nUpdating details for Car ID: {self.car_id}")
        print("Press Enter to keep current value.")

        try:
            brand = input(f"Brand [{self.brand}]: ").strip()
        except EOFError:
            brand = ""
        if brand:
            self.brand = brand

        try:
            model = input(f"Model [{self.model}]: ").strip()
        except EOFError:
            model = ""
        if model:
            self.model = model

        try:
            year_input = input(f"Year [{self.year}]: ").strip()
        except EOFError:
            year_input = ""
        if year_input:
            try:
                self.year = int(year_input)
            except ValueError:
                print("Invalid year. Keeping current value.")

        try:
            color = input(f"Color [{self.color}]: ").strip()
        except EOFError:
            color = ""
        if color:
            self.color = color

        try:
            price_input = input(f"Price [${self.price:,.2f}]: ").strip()
        except EOFError:
            price_input = ""
        if price_input:
            try:
                new_price = float(price_input)
                if new_price <= 0:
                    print("Price must be greater than zero. Keeping current value.")
                else:
                    self.price = new_price
            except ValueError:
                print("Invalid price. Keeping current value.")

        print("\nCar details updated successfully!")

    def to_dict(self):
        return {
            "car_id": self.car_id,
            "brand": self.brand,
            "model": self.model,
            "year": self.year,
            "color": self.color,
            "price": self.price,
            "is_available": self.is_available,
        }

    @classmethod
    def from_dict(cls, data):
        car = cls(
            car_id=data["car_id"],
            brand=data["brand"],
            model=data["model"],
            year=data["year"],
            color=data["color"],
            price=data["price"],
        )
        car.is_available = data.get("is_available", True)
        return car
