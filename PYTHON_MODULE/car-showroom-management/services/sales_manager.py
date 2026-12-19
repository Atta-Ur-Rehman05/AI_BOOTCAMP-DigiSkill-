import json
import os
from models.customer import Customer
from models.sale import Sale


class SalesManager:
    def __init__(self, customers_file="data/customers.json", sales_file="data/sales.json"):
        self.customers = []
        self.sales = []
        self.customers_file = customers_file
        self.sales_file = sales_file

    def register_customer(self, customer):
        """Register a new customer. Returns False if duplicate ID."""
        for existing in self.customers:
            if existing.customer_id == customer.customer_id:
                return False
        self.customers.append(customer)
        self.save_customers_to_file()
        return True

    def view_customers(self):
        """Display all registered customers."""
        if not self.customers:
            print("No registered customers.")
            return
        print(f"\n{'=' * 50}")
        print(f"TOTAL CUSTOMERS: {len(self.customers)}")
        print(f"{'=' * 50}")
        for customer in self.customers:
            customer.display_customer()
            print()

    def sell_car(self, car, customer):
        """Record a sale. Returns a Sale object or None if car unavailable."""
        if not car.is_available:
            return None
        sale_id = f"S{len(self.sales) + 1:03d}"
        sale = Sale(sale_id, car.car_id, customer.customer_id, car.price)
        self.sales.append(sale)
        car.is_available = False
        self.save_customers_to_file()
        self.save_sales_to_file()
        return sale

    def view_sales_history(self):
        """Display all completed sales."""
        if not self.sales:
            print("No sales history.")
            return
        print(f"\n{'=' * 50}")
        print(f"TOTAL SALES: {len(self.sales)}")
        print(f"{'=' * 50}")
        for sale in self.sales:
            sale.display_sale()
            print()

    def calculate_sale_price(self, car_price):
        """Calculate the final sale price (currently just the car's price)."""
        return car_price

    def save_customers_to_file(self):
        """Save all customers to the JSON data file."""
        data = [customer.to_dict() for customer in self.customers]
        directory = os.path.dirname(self.customers_file)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        with open(self.customers_file, "w") as file:
            json.dump(data, file, indent=4)

    def save_sales_to_file(self):
        """Save all sales to the JSON data file."""
        data = [sale.to_dict() for sale in self.sales]
        directory = os.path.dirname(self.sales_file)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        with open(self.sales_file, "w") as file:
            json.dump(data, file, indent=4)

    def load_from_file(self):
        """Load customers and sales from JSON data files."""
        self._load_customers()
        self._load_sales()

    def _load_customers(self):
        """Load customers from JSON file."""
        if not os.path.exists(self.customers_file):
            print(f"Data file '{self.customers_file}' not found. Starting with empty customers.")
            return
        try:
            with open(self.customers_file, "r") as file:
                content = file.read().strip()
                if not content:
                    print("Customers file is empty. Starting with empty customers.")
                    return
                data = json.loads(content)
                self.customers = [Customer.from_dict(item) for item in data]
                print(f"Loaded {len(self.customers)} customer record(s) from '{self.customers_file}'.")
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading customers file: {e}. Starting with empty customers.")
            self.customers = []

    def _load_sales(self):
        """Load sales from JSON file."""
        if not os.path.exists(self.sales_file):
            print(f"Data file '{self.sales_file}' not found. Starting with empty sales.")
            return
        try:
            with open(self.sales_file, "r") as file:
                content = file.read().strip()
                if not content:
                    print("Sales file is empty. Starting with empty sales.")
                    return
                data = json.loads(content)
                self.sales = [Sale.from_dict(item) for item in data]
                print(f"Loaded {len(self.sales)} sale record(s) from '{self.sales_file}'.")
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading sales file: {e}. Starting with empty sales.")
            self.sales = []
