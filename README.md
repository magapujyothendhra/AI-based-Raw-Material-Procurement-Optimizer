# Grocery Checker

A lightweight desktop application built with **Python** and **Tkinter** for entering grocery items and calculating item-wise and overall costs.

> **Project scope:** This repository currently contains a basic grocery cost calculator. It does not implement the AI-based raw-material procurement features suggested by the repository's current name.

## Features

- Enter a grocery item name, quantity, and price per unit.
- Validate that quantity and price are numeric and greater than zero.
- Reject blank item names and invalid values with an error dialog.
- Calculate each item's amount as quantity × unit price.
- Display accepted items in a list.
- Recalculate and display the running total to two decimal places.

## Technology

- **Language:** Python 3
- **GUI:** Tkinter
- **Other libraries:** `tkinter.messagebox` (Python standard library)

No third-party Python packages are required. Tkinter must be available in your Python installation.

## Run the application

1. Install Python 3.
2. Make sure Tkinter is installed and enabled for your Python distribution.
3. Clone or download this repository.
4. Open a terminal in the project folder.
5. Run:

```bash
python "import tkinter as tk.py"
```

The Grocery Checker window should open.

## How to use

1. Enter the grocery item name.
2. Enter a positive whole-number quantity.
3. Enter a positive unit price.
4. Click **Add Item**.
5. Check the item row and updated total.
6. Repeat to add more items.

### Calculation

```
Item amount = Quantity × Unit price
Grand total = Sum of all accepted item amounts
```

## Project structure

```
.
├── import tkinter as tk.py   # Main Tkinter application
├── README.md                 # Project overview and run instructions
├── .gitignore                # Common local Python files to ignore
└── docs/
    └── PROJECT_REPORT.md     # Detailed project documentation
```

## Current limitations

- Items are kept in memory and are lost when the application closes.
- There are no edit or delete controls.
- The app does not save or export receipts.
- There is no database, login, inventory, supplier, or procurement module.
- The current code does not use AI or machine learning.

## Possible future improvements

- Add edit and delete operations.
- Save and load shopping lists using CSV, JSON, or SQLite.
- Export a receipt.
- Add a budget limit and spending warning.
- Improve the layout and add automated tests.

## Documentation

See [docs/PROJECT_REPORT.md](docs/PROJECT_REPORT.md) for the expanded project documentation.

## References

- [Python documentation](https://docs.python.org/3/)
- [Tkinter documentation](https://docs.python.org/3/library/tkinter.html)
