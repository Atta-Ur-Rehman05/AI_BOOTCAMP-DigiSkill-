class Customer:
    def __init__(self, customer_id, name, phone, email):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email

    def display_customer(self):
        print("=" * 40)
        print(f"Customer ID: {self.customer_id}")
        print(f"Name       : {self.name}")
        print(f"Phone      : {self.phone}")
        print(f"Email      : {self.email}")
        print("=" * 40)

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            customer_id=data["customer_id"],
            name=data["name"],
            phone=data["phone"],
            email=data["email"],
        )
