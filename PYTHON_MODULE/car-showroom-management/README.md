# Car Showroom Management System (CLI)

A beginner-friendly console-based Car Showroom Management System built with core Python.

## Features

- Add new cars to inventory with unique IDs
- View all cars and available cars
- Search for a car by ID
- Update car information (brand, model, year, color, price)
- Remove cars from inventory
- Register customers with unique IDs
- View registered customers
- Sell cars to registered customers (marks car as sold)
- View sales history
- JSON-based data persistence (auto-save on every change)
- Input validation and exception handling

## Project Structure

```
car-showroom-management/
├── main.py                     # Entry point: CLI menu & user interaction
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore rules
├── test_all.py                 # Comprehensive test suite (78 tests)
│
├── models/                     # Data models (object blueprints)
│   ├── __init__.py
│   ├── car.py                  # Car class: attributes, display_info, update_price, update_details, to_dict, from_dict
│   ├── customer.py             # Customer class: attributes, display_customer, to_dict, from_dict
│   └── sale.py                 # Sale class: attributes, display_sale, to_dict, from_dict
│
├── services/                   # Business logic (manages lists of objects)
│   ├── __init__.py
│   ├── showroom.py             # Showroom class: CRUD on cars + JSON persistence
│   └── sales_manager.py        # SalesManager class: customers + sales + JSON persistence
│
├── utils/                      # Helper utilities
│   ├── __init__.py
│   └── validators.py           # Validation: IDs, prices, years, non-empty strings
│
└── data/                       # JSON persistent storage
    ├── cars.json               # Car records
    ├── customers.json          # Customer records
    └── sales.json              # Sale records
```

## File Responsibilities

| File | Responsibility |
|------|----------------|
| `main.py` | Entry point. Displays the main menu, reads user choice, validates input, calls service methods. Handles `KeyboardInterrupt`, `EOFError`, and unexpected errors. |
| `models/car.py` | Defines the `Car` class with attributes (id, brand, model, year, color, price, is_available) and methods (`display_info`, `update_price`, `update_details`, `to_dict`, `from_dict`). |
| `models/customer.py` | Defines the `Customer` class with attributes (id, name, phone, email) and methods (`display_customer`, `to_dict`, `from_dict`). |
| `models/sale.py` | Defines the `Sale` class with attributes (id, car_id, customer_id, car_price, sale_date) and methods (`display_sale`, `to_dict`, `from_dict`). |
| `services/showroom.py` | Defines `Showroom` class. Manages car inventory list. Implements add, view, search, update, remove. Auto-saves to JSON after every change. |
| `services/sales_manager.py` | Defines `SalesManager` class. Manages customers and sales. Implements register, view, sell, calculate price, view history. Auto-saves to JSON after every change. |
| `utils/validators.py` | Helper functions to validate car IDs, customer IDs, prices, years, and non-empty strings. |
| `data/cars.json` | Persistent storage for car records. |
| `data/customers.json` | Persistent storage for customer records. |
| `data/sales.json` | Persistent storage for sale records. |

## How Classes Interact

```
main.py  ──calls──►  showroom.py  ──uses──►  car.py
       │              │
       │              └──uses──►  validators.py
       │
       └──calls──►  sales_manager.py ──uses──►  customer.py
                                                └──uses──►  sale.py
                                                       └──uses──►  validators.py
```

- **Showroom** creates and stores `Car` objects in a list.
- **SalesManager** creates and stores `Customer` and `Sale` objects in lists.
- **Sale** references a `Car` via `car_id` and a `Customer` via `customer_id`.
- When a car is sold, `SalesManager.sell_car()` sets `car.is_available = False` and creates a `Sale` record.

## Business Rules

| Rule | Enforcement |
|------|-------------|
| Unique car ID | Checked before adding; duplicates rejected |
| Price > 0 | Validated on add; zero/negative rejected |
| Valid year | 1900 to current year + 1 |
| Car starts available | `is_available = True` by default |
| Sold car not resellable | `is_available` checked before sale |
| Unique customer ID | Checked before registering; duplicates rejected |
| Customer must exist to buy | Verified before creating sale |

## Application Workflow

1. Application starts and loads data from JSON files
2. Main menu displays 11 options
3. User selects an operation (1-11)
4. Input is validated before processing
5. Operation executes and changes are saved to JSON
6. Menu returns until user selects Exit (11)

## Getting Started

### Prerequisites

- Python 3.x (no external libraries required)

### Run the Application

```bash
cd car-showroom-management
python main.py
```

### Menu Options

| Choice | Action |
|--------|--------|
| 1 | Add a new car (with input validation) |
| 2 | View all cars in inventory |
| 3 | View only available cars |
| 4 | Search for a car by ID |
| 5 | Update car information |
| 6 | Remove a car from inventory |
| 7 | Register a new customer |
| 8 | View all registered customers |
| 9 | Sell a car to a customer |
| 10 | View sales history |
| 11 | Exit the application |

## Data Persistence

All data is automatically saved to JSON files after every add, update, remove, register, or sell operation. When the application starts, it loads existing records from:
- `data/cars.json`
- `data/customers.json`
- `data/sales.json`

Missing, empty, or corrupt JSON files are handled gracefully.

## Running Tests

A comprehensive test suite is included:

```bash
python test_all.py
```

Tests cover:
- `Car` class: attributes, `to_dict`, `from_dict` roundtrip
- `Customer` and `Sale` classes: attributes, serialization
- `Showroom`: CRUD operations, duplicate prevention
- `SalesManager`: customer registration, car sales, duplicate prevention
- `validators`: ID, price, year, non-empty checks
- JSON persistence: save/load, missing/empty/corrupt file handling

**78 tests, all passing.**

## Technologies Used

- Python 3.x (standard library only)
- `json` module for data persistence
- `os` module for file path operations
- `datetime` module for sale timestamps

## License

This project is open source and available for educational use.
