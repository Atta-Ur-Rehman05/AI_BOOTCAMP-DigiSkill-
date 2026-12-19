"""
Comprehensive test suite for Car Showroom Management System.
Run with: python test_all.py
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.car import Car
from models.customer import Customer
from models.sale import Sale
from services.showroom import Showroom
from services.sales_manager import SalesManager
from utils.validators import (
    is_valid_car_id, is_valid_customer_id, is_valid_price,
    is_valid_year, is_not_empty
)

PASS = 0
FAIL = 0


def check(name, condition, expected=True):
    global PASS, FAIL
    if condition == expected:
        PASS += 1
        print(f"  PASS: {name}")
    else:
        FAIL += 1
        print(f"  FAIL: {name} (got {condition}, expected {expected})")


# ============================================================================
# Phase 2: Car Class Tests
# ============================================================================
def test_car_class():
    print("\n=== Car Class Tests ===")

    c = Car("C001", "Toyota", "Corolla", 2020, "Red", 25000.00)
    check("car_id", c.car_id == "C001")
    check("brand", c.brand == "Toyota")
    check("model", c.model == "Corolla")
    check("year", c.year == 2020)
    check("color", c.color == "Red")
    check("price", c.price == 25000.00)
    check("is_available default True", c.is_available is True)

    # to_dict / from_dict roundtrip
    d = c.to_dict()
    assert set(d.keys()) == {"car_id", "brand", "model", "year", "color", "price", "is_available"}
    c2 = Car.from_dict(d)
    check("from_dict roundtrip id", c2.car_id == "C001")
    check("from_dict roundtrip brand", c2.brand == "Toyota")
    check("from_dict roundtrip price", c2.price == 25000.00)
    check("from_dict roundtrip available", c2.is_available is True)

    # from_dict with missing is_available
    d_no_avail = {"car_id": "C002", "brand": "Honda", "model": "Civic", "year": 2019,
                  "color": "Blue", "price": 22000.0}
    c3 = Car.from_dict(d_no_avail)
    check("from_dict missing is_available defaults True", c3.is_available is True)

    print("  Car class tests complete.")


# ============================================================================
# Phase 3: Customer and Sale Class Tests
# ============================================================================
def test_customer_sale_classes():
    print("\n=== Customer and Sale Class Tests ===")

    # Customer
    cu = Customer("CU001", "Alice Smith", "555-1234", "alice@email.com")
    check("customer_id", cu.customer_id == "CU001")
    check("name", cu.name == "Alice Smith")
    check("phone", cu.phone == "555-1234")
    check("email", cu.email == "alice@email.com")

    d = cu.to_dict()
    cu2 = Customer.from_dict(d)
    check("Customer from_dict roundtrip", cu2.name == "Alice Smith")

    # Sale
    s = Sale("S001", "C001", "CU001", 25000.00)
    check("sale_id", s.sale_id == "S001")
    check("car_id", s.car_id == "C001")
    check("customer_id", s.customer_id == "CU001")
    check("car_price", s.car_price == 25000.00)
    check("sale_date auto-generated", s.sale_date is not None and len(s.sale_date) > 0)

    # Sale with custom date
    s2 = Sale("S002", "C002", "CU002", 22000.00, "2026-12-15 10:30:00")
    check("Sale custom date", s2.sale_date == "2026-12-15 10:30:00")

    sd = s2.to_dict()
    s3 = Sale.from_dict(sd)
    check("Sale from_dict roundtrip", s3.car_price == 22000.00)

    print("  Customer and Sale class tests complete.")


# ============================================================================
# Phase 4: Showroom CRUD Tests
# ============================================================================
def test_showroom_crud():
    print("\n=== Showroom CRUD Tests ===")

    showroom = Showroom(data_file="data/test_showroom.json")

    # Add cars
    c1 = Car("C001", "Toyota", "Corolla", 2020, "Red", 25000.00)
    c2 = Car("C002", "Honda", "Civic", 2019, "Blue", 22000.00)
    check("add C001", showroom.add_car(c1) is True)
    check("add C002", showroom.add_car(c2) is True)

    # Duplicate
    c_dup = Car("C001", "Toyota", "Camry", 2022, "White", 30000.00)
    check("add duplicate C001", showroom.add_car(c_dup) is False)

    # View count
    check("car count", len(showroom.cars) == 2)

    # Search
    check("search existing", showroom.search_car("C001") is not None)
    check("search missing", showroom.search_car("C999") is None)

    # Update (non-interactive - just check search)
    check("update existing found", showroom.search_car("C001") is not None)
    check("update missing", showroom.update_car("C999") is False)

    # Remove
    check("remove C001", showroom.remove_car("C001") is True)
    check("remove C999 missing", showroom.remove_car("C999") is False)
    check("after remove count", len(showroom.cars) == 1)

    # Cleanup
    if os.path.exists("data/test_showroom.json"):
        os.remove("data/test_showroom.json")

    print("  Showroom CRUD tests complete.")


# ============================================================================
# Phase 5: SalesManager Tests
# ============================================================================
def test_sales_manager():
    print("\n=== SalesManager Tests ===")

    sm = SalesManager(
        customers_file="data/test_customers.json",
        sales_file="data/test_sales.json"
    )

    # Register customers
    cu1 = Customer("CU001", "Alice Smith", "555-1234", "alice@email.com")
    cu2 = Customer("CU002", "Bob Jones", "555-5678", "bob@email.com")
    check("register CU001", sm.register_customer(cu1) is True)
    check("register CU002", sm.register_customer(cu2) is True)

    # Duplicate
    cu_dup = Customer("CU001", "Duplicate", "555-0000", "dup@email.com")
    check("register duplicate CU001", sm.register_customer(cu_dup) is False)

    # Customer count
    check("customer count", len(sm.customers) == 2)

    # Sell car
    c1 = Car("C001", "Toyota", "Corolla", 2020, "Red", 25000.00)
    check("sell C001 to CU001", sm.sell_car(c1, cu1) is not None)
    check("car not available after sale", c1.is_available is False)

    # Sell already-sold car
    check("sell already-sold car", sm.sell_car(c1, cu2) is None)

    # Sales count
    check("sale count", len(sm.sales) == 1)

    # Sale details
    sale = sm.sales[0]
    check("sale car_id", sale.car_id == "C001")
    check("sale customer_id", sale.customer_id == "CU001")
    check("sale price", sale.car_price == 25000.00)

    # Calculate sale price
    check("calculate_sale_price", sm.calculate_sale_price(25000.00) == 25000.00)

    # Cleanup
    for f in ["data/test_customers.json", "data/test_sales.json"]:
        if os.path.exists(f):
            os.remove(f)

    print("  SalesManager tests complete.")


# ============================================================================
# Validators Tests
# ============================================================================
def test_validators():
    print("\n=== Validators Tests ===")

    # is_not_empty
    check("not empty 'hello'", is_not_empty("hello") is True)
    check("not empty spaces", is_not_empty("   ") is False)
    check("not empty empty string", is_not_empty("") is False)
    check("not empty None", is_not_empty(None) is False)

    # is_valid_price
    check("price 100 valid", is_valid_price(100) is True)
    check("price 0 invalid", is_valid_price(0) is False)
    check("price -50 invalid", is_valid_price(-50) is False)
    check("price 'abc' invalid", is_valid_price("abc") is False)
    check("price 25000.50 valid", is_valid_price(25000.50) is True)

    # is_valid_year
    import datetime
    current_year = datetime.datetime.now().year
    check("year 2020 valid", is_valid_year(2020) is True)
    check("year 1900 valid", is_valid_year(1900) is True)
    check(f"year {current_year + 1} valid", is_valid_year(current_year + 1) is True)
    check("year 1899 invalid", is_valid_year(1899) is False)
    check(f"year {current_year + 2} invalid", is_valid_year(current_year + 2) is False)
    check("year 'abc' invalid", is_valid_year("abc") is False)

    # is_valid_car_id
    cars = [Car("C001", "Toyota", "Corolla", 2020, "Red", 25000.00)]
    check("valid car ID C002", is_valid_car_id("C002", cars) is True)
    check("duplicate car ID C001", is_valid_car_id("C001", cars) is False)
    check("empty car ID", is_valid_car_id("", cars) is False)
    check("whitespace car ID", is_valid_car_id("   ", cars) is False)

    # is_valid_customer_id
    customers = [Customer("CU001", "Alice", "555-1234", "a@x.com")]
    check("valid customer ID CU002", is_valid_customer_id("CU002", customers) is True)
    check("duplicate customer ID CU001", is_valid_customer_id("CU001", customers) is False)
    check("empty customer ID", is_valid_customer_id("", customers) is False)

    print("  Validators tests complete.")


# ============================================================================
# JSON Persistence Tests
# ============================================================================
def test_json_persistence():
    print("\n=== JSON Persistence Tests ===")

    # Showroom persistence
    cars_file = "data/test_persist_cars.json"
    if os.path.exists(cars_file):
        os.remove(cars_file)

    showroom = Showroom(data_file=cars_file)
    showroom.add_car(Car("C001", "Toyota", "Corolla", 2020, "Red", 25000.00))
    showroom.add_car(Car("C002", "Honda", "Civic", 2019, "Blue", 22000.00))

    check("cars file created", os.path.exists(cars_file) is True)

    showroom2 = Showroom(data_file=cars_file)
    showroom2.load_from_file()
    check("loaded 2 cars", len(showroom2.cars) == 2)
    check("loaded C001 brand", showroom2.search_car("C001").brand == "Toyota")

    # Missing file
    showroom3 = Showroom(data_file="data/missing_cars.json")
    showroom3.load_from_file()
    check("missing file -> empty", len(showroom3.cars) == 0)

    # Empty file
    empty_file = "data/test_empty_cars.json"
    with open(empty_file, "w") as f:
        f.write("")
    showroom4 = Showroom(data_file=empty_file)
    showroom4.load_from_file()
    check("empty file -> empty", len(showroom4.cars) == 0)

    # Cleanup
    for f in [cars_file, empty_file]:
        if os.path.exists(f):
            os.remove(f)

    # SalesManager persistence
    cust_file = "data/test_persist_cust.json"
    sales_file = "data/test_persist_sales.json"
    for f in [cust_file, sales_file]:
        if os.path.exists(f):
            os.remove(f)

    sm = SalesManager(customers_file=cust_file, sales_file=sales_file)
    sm.register_customer(Customer("CU001", "Alice", "555-1234", "a@x.com"))
    c = Car("C001", "Toyota", "Corolla", 2020, "Red", 25000.00)
    sm.sell_car(c, sm.customers[0])

    check("customers file created", os.path.exists(cust_file) is True)
    check("sales file created", os.path.exists(sales_file) is True)

    sm2 = SalesManager(customers_file=cust_file, sales_file=sales_file)
    sm2.load_from_file()
    check("loaded 1 customer", len(sm2.customers) == 1)
    check("loaded 1 sale", len(sm2.sales) == 1)

    # Cleanup
    for f in [cust_file, sales_file]:
        if os.path.exists(f):
            os.remove(f)

    print("  JSON persistence tests complete.")


# ============================================================================
# Main
# ============================================================================
if __name__ == "__main__":
    test_car_class()
    test_customer_sale_classes()
    test_showroom_crud()
    test_sales_manager()
    test_validators()
    test_json_persistence()

    print(f"\n{'=' * 50}")
    print(f"Results: {PASS} passed, {FAIL} failed out of {PASS + FAIL}")
    print(f"{'=' * 50}")
    if FAIL > 0:
        sys.exit(1)
    else:
        print("All tests passed!")
