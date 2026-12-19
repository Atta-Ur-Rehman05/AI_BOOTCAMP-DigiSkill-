from services.showroom import Showroom
from services.sales_manager import SalesManager
from utils.validators import (
    is_valid_car_id,
    is_valid_customer_id,
    is_valid_price,
    is_valid_year,
    is_not_empty,
)
from models.car import Car
from models.customer import Customer


def display_main_menu():
    """Display the main application menu."""
    print("\n" + "=" * 40)
    print("      CAR SHOWROOM MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add New Car")
    print("2. View All Cars")
    print("3. View Available Cars")
    print("4. Search Car")
    print("5. Update Car Information")
    print("6. Remove Car")
    print("7. Register Customer")
    print("8. View Customers")
    print("9. Sell a Car")
    print("10. View Sales History")
    print("11. Exit")
    print("=" * 40)


def get_valid_input(prompt, validator, error_message, context=None):
    """Prompt user for input until it passes validation.

    Args:
        prompt: Input prompt message.
        validator: Validation function to call.
        error_message: Error message to show on invalid input.
        context: Optional context passed to validator (e.g., cars list).

    Returns:
        Validated user input string.
    """
    while True:
        try:
            user_input = input(prompt).strip()
            if context is not None:
                if validator(user_input, context):
                    return user_input
            else:
                if validator(user_input):
                    return user_input
            print(error_message)
        except EOFError:
            print("\nInput cancelled. Returning to main menu.")
            return None


def add_car_ui(showroom):
    """Handle adding a new car through user input."""
    print("\n--- Add New Car ---")

    car_id = get_valid_input(
        "Enter Car ID: ",
        is_valid_car_id,
        "Error: Car ID cannot be empty or duplicate.",
        context=showroom.cars,
    )
    if car_id is None:
        return

    brand = get_valid_input(
        "Enter Brand: ",
        is_not_empty,
        "Error: Brand cannot be empty.",
    )
    if brand is None:
        return

    model = get_valid_input(
        "Enter Model: ",
        is_not_empty,
        "Error: Model cannot be empty.",
    )
    if model is None:
        return

    while True:
        try:
            year_input = input("Enter Year: ").strip()
            if not year_input:
                print("Error: Year cannot be empty.")
                continue
            if not is_valid_year(year_input):
                print("Error: Year must be between 1900 and next year.")
                continue
            year = int(year_input)
            break
        except EOFError:
            print("\nInput cancelled. Returning to main menu.")
            return
        except ValueError:
            print("Error: Please enter a valid year.")

    color = get_valid_input(
        "Enter Color: ",
        is_not_empty,
        "Error: Color cannot be empty.",
    )
    if color is None:
        return

    while True:
        try:
            price_input = input("Enter Price: ").strip()
            if not price_input:
                print("Error: Price cannot be empty.")
                continue
            if not is_valid_price(price_input):
                print("Error: Price must be greater than zero.")
                continue
            price = float(price_input)
            break
        except EOFError:
            print("\nInput cancelled. Returning to main menu.")
            return
        except ValueError:
            print("Error: Please enter a valid price.")

    car = Car(car_id, brand, model, year, color, price)

    try:
        if showroom.add_car(car):
            print("Car added successfully!")
        else:
            print("Error: A car with this ID already exists.")
    except Exception as e:
        print(f"Unexpected error adding car: {e}")


def view_all_cars_ui(showroom):
    """Display all cars in inventory."""
    print("\n--- All Cars ---")
    try:
        showroom.view_all_cars()
    except Exception as e:
        print(f"Error viewing cars: {e}")


def view_available_cars_ui(showroom):
    """Display only available cars."""
    print("\n--- Available Cars ---")
    try:
        showroom.view_available_cars()
    except Exception as e:
        print(f"Error viewing available cars: {e}")


def search_car_ui(showroom):
    """Search for a car by ID."""
    print("\n--- Search Car ---")
    car_id = input("Enter Car ID to search: ").strip()
    if not car_id:
        print("Error: Car ID cannot be empty.")
        return
    try:
        car = showroom.search_car(car_id)
        if car:
            car.display_info()
        else:
            print(f"No car found with ID: {car_id}")
    except Exception as e:
        print(f"Error searching for car: {e}")


def update_car_ui(showroom):
    """Update car details."""
    print("\n--- Update Car ---")
    car_id = input("Enter Car ID to update: ").strip()
    if not car_id:
        print("Error: Car ID cannot be empty.")
        return
    try:
        if showroom.update_car(car_id):
            print("Car updated successfully!")
        else:
            print(f"No car found with ID: {car_id}")
    except Exception as e:
        print(f"Error updating car: {e}")


def remove_car_ui(showroom):
    """Remove a car from inventory."""
    print("\n--- Remove Car ---")
    car_id = input("Enter Car ID to remove: ").strip()
    if not car_id:
        print("Error: Car ID cannot be empty.")
        return
    try:
        if showroom.remove_car(car_id):
            print("Car removed successfully!")
        else:
            print(f"No car found with ID: {car_id}")
    except Exception as e:
        print(f"Error removing car: {e}")


def register_customer_ui(sales_manager):
    """Handle registering a new customer through user input."""
    print("\n--- Register Customer ---")

    customer_id = get_valid_input(
        "Enter Customer ID: ",
        is_valid_customer_id,
        "Error: Customer ID cannot be empty or duplicate.",
        context=sales_manager.customers,
    )
    if customer_id is None:
        return

    name = get_valid_input(
        "Enter Name: ",
        is_not_empty,
        "Error: Name cannot be empty.",
    )
    if name is None:
        return

    phone = get_valid_input(
        "Enter Phone: ",
        is_not_empty,
        "Error: Phone cannot be empty.",
    )
    if phone is None:
        return

    email = get_valid_input(
        "Enter Email: ",
        is_not_empty,
        "Error: Email cannot be empty.",
    )
    if email is None:
        return

    customer = Customer(customer_id, name, phone, email)

    try:
        if sales_manager.register_customer(customer):
            print("Customer registered successfully!")
        else:
            print("Error: A customer with this ID already exists.")
    except Exception as e:
        print(f"Unexpected error registering customer: {e}")


def view_customers_ui(sales_manager):
    """Display all registered customers."""
    print("\n--- All Customers ---")
    try:
        sales_manager.view_customers()
    except Exception as e:
        print(f"Error viewing customers: {e}")


def sell_car_ui(showroom, sales_manager):
    """Handle selling a car to a customer."""
    print("\n--- Sell a Car ---")
    car_id = input("Enter Car ID to sell: ").strip()
    if not car_id:
        print("Error: Car ID cannot be empty.")
        return

    try:
        car = showroom.search_car(car_id)
        if car is None:
            print(f"No car found with ID: {car_id}")
            return

        if not car.is_available:
            print(f"Car {car_id} is already sold.")
            return

        customer_id = input("Enter Customer ID: ").strip()
        if not customer_id:
            print("Error: Customer ID cannot be empty.")
            return

        customer = None
        for c in sales_manager.customers:
            if c.customer_id == customer_id:
                customer = c
                break

        if customer is None:
            print(f"No customer found with ID: {customer_id}")
            return

        sale = sales_manager.sell_car(car, customer)
        if sale:
            print("Sale completed successfully!")
            sale.display_sale()
            # Persist the car's updated availability status
            showroom.save_to_file()
        else:
            print("Sale failed.")
    except Exception as e:
        print(f"Error selling car: {e}")


def view_sales_history_ui(sales_manager):
    """Display all completed sales."""
    print("\n--- Sales History ---")
    try:
        sales_manager.view_sales_history()
    except Exception as e:
        print(f"Error viewing sales history: {e}")


def main():
    """Main entry point for the application."""
    showroom = Showroom()
    sales_manager = SalesManager()

    showroom.load_from_file()
    sales_manager.load_from_file()

    while True:
        try:
            display_main_menu()
            choice = input("Enter your choice (1-11): ").strip()
        except EOFError:
            print("\nInput ended. Goodbye!")
            break
        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user. Goodbye!")
            break

        try:
            if choice == "1":
                add_car_ui(showroom)
            elif choice == "2":
                view_all_cars_ui(showroom)
            elif choice == "3":
                view_available_cars_ui(showroom)
            elif choice == "4":
                search_car_ui(showroom)
            elif choice == "5":
                update_car_ui(showroom)
            elif choice == "6":
                remove_car_ui(showroom)
            elif choice == "7":
                register_customer_ui(sales_manager)
            elif choice == "8":
                view_customers_ui(sales_manager)
            elif choice == "9":
                sell_car_ui(showroom, sales_manager)
            elif choice == "10":
                view_sales_history_ui(sales_manager)
            elif choice == "11":
                print("\nThank you for using Car Showroom Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 11.")
        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"\nUnexpected error: {e}")
            print("Returning to main menu...")


if __name__ == "__main__":
    main()
