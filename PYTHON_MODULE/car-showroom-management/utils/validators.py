import datetime


def is_valid_car_id(car_id, cars):
    """Check if a car ID is valid (not empty and not duplicate)."""
    if not car_id or not car_id.strip():
        return False
    for car in cars:
        if car.car_id == car_id.strip():
            return False
    return True


def is_valid_customer_id(customer_id, customers):
    """Check if a customer ID is valid (not empty and not duplicate)."""
    if not customer_id or not customer_id.strip():
        return False
    for customer in customers:
        if customer.customer_id == customer_id.strip():
            return False
    return True


def is_valid_price(price):
    """Check if price is a positive number."""
    try:
        price_float = float(price)
        return price_float > 0
    except (ValueError, TypeError):
        return False


def is_valid_year(year):
    """Check if year is valid (between 1900 and current year + 1)."""
    try:
        year_int = int(year)
        current_year = datetime.datetime.now().year
        return 1900 <= year_int <= current_year + 1
    except (ValueError, TypeError):
        return False


def is_not_empty(value):
    """Check if a string value is not empty after stripping."""
    return value is not None and str(value).strip() != ""
