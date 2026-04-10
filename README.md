# Point of Sales (PoS) System

A fully functional, desktop-based Point of Sales (PoS) system built in Python. This project was developed in three phases, evolving from a simple in-memory domain model to a fully persistent application with a Model-View-Controller (MVC) architecture and a Graphical User Interface (GUI). 

##  Tech Stack & Architecture
* **Language:** Python 3.9+
* **Architecture:** Model-View-Controller (MVC)
* **GUI Framework:** PyQt6 (`QTableView`, `QPlainTextEdit`)
* **Data Persistence:** Data Access Object (DAO) pattern using `json` (products), `pickle` (sales), and flat text files (user credentials).
* **Security:** Passwords hashed using SHA-256.
* **Testing:** Automated unit, controller, and integration testing using Python's built-in `unittest` framework.

---

## Key Features
* **Authentication:** Secure user login and logout system verifying SHA-256 hashed passwords.
* **Product Management (CRUD):** Create, retrieve, update, and delete products using universal product codes (UPC).
* **Sales Transactions:** Initiate sales, add line items (automatically fetching current product prices), calculate totals including GST (5%) and PST (7%), and cancel active sales.
* **Receipt Generation:** Automatically generate and display formatted sale receipts upon finishing a transaction.
* **Data Persistence:** Automatic saving and loading of system state, ensuring no data is lost between sessions. 

---

## Project Evolution (The 3 Phases)

This repository is the culmination of three progressive assignments:

* **Phase 1 (In-Memory Model):** Developed the core domain model (`Product`, `Sale`, `SaleLineItem`) and the central `Controller`. Implemented the core business logic and validated it using strict controller tests and unit tests.
* **Phase 2 (Persistence Layer):** Refactored the architecture to decouple data storage by implementing Data Access Objects (DAOs). Added serialization to store products as JSON (`products.json`), sales as binary files (`sales.dat`), and integrated secure password reading from `users.txt`. Handled custom exceptions and built integration tests.
* **Phase 3 (Graphical User Interface):** Replaced a prototype Command-Line Interface (CLI) with a robust GUI using PyQt6. Connected the View to the Controller, ensuring the underlying model updates seamlessly through user interactions.

---

## Repository Structure
```text
groupXXX/
│
├── pos/
│   ├── main.py                # Main entry point for the application
│   ├── controller.py          # Core controller handling business logic
│   ├── configuration.py       # Configuration settings (e.g., autosave toggles)
│   ├── product.py             # Product model
│   ├── sale.py                # Sale model
│   ├── sale_line_item.py      # Sale Line Item model
│   │
│   ├── cli/                   # Prototype Command-Line Interface
│   ├── gui/                   # PyQt6 GUI files (pos_gui.py)
│   ├── exception/             # Custom exception classes
│   │
│   ├── dao/                   # Data Access Objects
│   │   ├── product_dao_json.py 
│   │   ├── sale_dao_pickle.py
│   │   ├── product_encoder.py / product_decoder.py
│   │
│   └── records/               # Persistent data storage files
│       ├── users.txt
│       ├── products.json
│       └── sales.dat
│
└── tests/                     # Automated Test Suites
    ├── controller_test.py
    ├── integration_test.py
    ├── product_test.py
    ├── sale_test.py
    └── sale_line_item_test.py
```
---

### Prerequisites
Make sure you have Python 3.9+ installed. You will also need to install the PyQt6 library:
```bash
pip install PyQt6
```

### Launching the Application
Navigate to the root directory of the repository (groupXXX) and run the main module.

To run the GUI version (Final Product):
```bash
python -m pos gui
```

To run the prototype CLI version:

```bash
python -m pos cli
```

### Running the Tests
To verify the integrity of the business logic and data persistence, run the automated test suites using the unittest framework from the root directory:

Run Controller Tests:

```Bash
python -m unittest -v ./tests/controller_test.py
```

Run Integration Tests (Tests DAOs and File I/O):

```Bash
python -m unittest -v ./tests/integration_test.py
```
