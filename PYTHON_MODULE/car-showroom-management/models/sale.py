from datetime import datetime


class Sale:
    def __init__(self, sale_id, car_id, customer_id, car_price, sale_date=None):
        self.sale_id = sale_id
        self.car_id = car_id
        self.customer_id = customer_id
        self.car_price = car_price
        self.sale_date = sale_date if sale_date else datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def display_sale(self):
        print("=" * 40)
        print(f"Sale ID    : {self.sale_id}")
        print(f"Car ID     : {self.car_id}")
        print(f"Customer ID: {self.customer_id}")
        print(f"Price      : ${self.car_price:,.2f}")
        print(f"Date       : {self.sale_date}")
        print("=" * 40)

    def to_dict(self):
        return {
            "sale_id": self.sale_id,
            "car_id": self.car_id,
            "customer_id": self.customer_id,
            "car_price": self.car_price,
            "sale_date": self.sale_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            sale_id=data["sale_id"],
            car_id=data["car_id"],
            customer_id=data["customer_id"],
            car_price=data["car_price"],
            sale_date=data.get("sale_date"),
        )
