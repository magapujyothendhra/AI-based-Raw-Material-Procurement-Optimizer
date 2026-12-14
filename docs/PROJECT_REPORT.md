# Grocery Checker – Project Documentation

**Student:** Magapu Jyothendhra  
**Programme:** B.Tech – Artificial Intelligence and Machine Learning  
**Institution:** St. Peter's Engineering College

## Abstract

Grocery Checker is a desktop application developed using Python and Tkinter. It accepts a grocery item name, quantity, and unit price. When the user adds an item, the application validates the values, calculates the item's amount, displays the entry, and updates the overall total.

The application uses two classes: `GroceryItem`, which stores one item and calculates its amount, and `GroceryApp`, which manages the interface, input validation, item collection, and total display. The current implementation stores entries only in memory for the duration of the session.

## 1. Problem statement

Manually calculating the amount for each grocery item and adding the amounts can cause arithmetic and recording errors. The project provides a small desktop interface that automates these calculations.

## 2. Objectives

- Provide a simple graphical interface for grocery entries.
- Accept an item name, quantity, and unit price.
- Validate numeric inputs and reject blank names or non-positive values.
- Calculate each item amount.
- Display accepted items and the running total.

## 3. Scope

The implemented application supports adding multiple grocery items in one running session. It does not include permanent storage, editing, deletion, receipt export, inventory management, supplier management, or AI/ML functionality.

## 4. Requirements

### Software

- Python 3
- Tkinter
- `tkinter.messagebox`

Tkinter is part of the Python standard library in many distributions, though some Linux installations may require a separate system package.

### Hardware

A standard desktop or laptop with a keyboard, display, and enough resources to run Python and a basic GUI is sufficient.

## 5. System design

The application follows an event-driven design:

1. The user enters the item details in Tkinter entry fields.
2. The Add Item button invokes `add_item()`.
3. Quantity is converted to an integer and price to a float.
4. The program rejects invalid numeric values, a blank item name, or values less than or equal to zero.
5. A `GroceryItem` object is created and appended to the in-memory list.
6. The item row is inserted into the listbox.
7. `update_total()` sums all item amounts and refreshes the total label.
8. The input fields are cleared.

### Class responsibilities

| Class | Responsibility |
|---|---|
| `GroceryItem` | Stores name, quantity, and price; its `total_price` property returns quantity × price. |
| `GroceryApp` | Builds the GUI, validates input, stores item objects, updates the listbox and total label. |

### Calculation

For each item:

`Item amount = Quantity × Unit price`

For all accepted items:

`Grand total = Sum of all item amounts`

## 6. Main modules

- **User interface:** Labels, entry fields, Add Item button, listbox, and total label.
- **Validation:** Checks numeric conversion, non-empty name, and positive quantity and price.
- **Item creation:** Creates and stores a `GroceryItem` instance.
- **Cost calculation:** Uses the `total_price` property.
- **Total update:** Sums item amounts and formats the displayed total to two decimal places.

## 7. Algorithm

1. Start the Tkinter application.
2. Accept item name, quantity, and price.
3. On Add Item, read the entered values.
4. Convert quantity and price to numeric values.
5. If conversion fails, show an error and stop processing the entry.
6. If the name is blank or quantity/price is not positive, show an error.
7. Otherwise create a `GroceryItem` object.
8. Append it to the item list and display it.
9. Recalculate the overall total.
10. Clear the fields and wait for another entry.

## 8. Illustrative test cases

These are expected outcomes derived from the source logic, not a claim that an automated test suite has been run.

| Scenario | Input | Expected outcome |
|---|---|---|
| Valid item | Rice, quantity 2, price 60 | Item amount 120; item is displayed. |
| Second valid item | Oil, quantity 1, price 150 | Running total becomes 270. |
| Non-numeric quantity | Quantity = abc | Error dialog; item is not added. |
| Non-numeric price | Price = xyz | Error dialog; item is not added. |
| Empty name | Blank name | Invalid-input dialog; item is not added. |
| Zero or negative quantity | Quantity ≤ 0 | Invalid-input dialog; item is not added. |
| Zero or negative price | Price ≤ 0 | Invalid-input dialog; item is not added. |

### Sample calculation

| Item | Quantity | Unit price | Amount |
|---|---:|---:|---:|
| Rice | 2 | ₹60.00 | ₹120.00 |
| Cooking oil | 1 | ₹150.00 | ₹150.00 |
| Sugar | 2 | ₹50.00 | ₹100.00 |
| **Grand total** | | | **₹370.00** |

## 9. Advantages

- Simple and beginner-friendly interface.
- Automatically calculates item amounts and the overall total.
- Basic input validation prevents invalid entries from being added.
- Uses object-oriented programming and event-driven GUI concepts.
- Runs locally without a network connection.

## 10. Limitations

- Entries are not saved after the application closes.
- Items cannot currently be edited or deleted.
- No receipt export, database, authentication, or cloud synchronization is implemented.
- No inventory or supplier management is implemented.
- No artificial intelligence or machine learning is used.
- The interface uses fixed widget placement.

## 11. Future enhancements

- Add edit and delete options.
- Save and load lists using CSV, JSON, or SQLite.
- Generate a printable or downloadable receipt.
- Add budget limits and spending alerts.
- Improve the layout and accessibility.
- Add unit tests for validation and calculations.

Any future AI/ML extension would require a separate, clearly defined feature, suitable data, model evaluation, and implementation. Such functionality is not part of the current source code.

## 12. Conclusion

Grocery Checker demonstrates a basic desktop application using Python and Tkinter. It accepts grocery item details, validates inputs, calculates item-wise costs, displays entries, and updates a running total. The project provides practical experience with classes, properties, event handling, GUI widgets, lists, and arithmetic operations. Persistent storage, receipt generation, and improved item management are suitable next steps.

## References

1. [Python 3 documentation](https://docs.python.org/3/)
2. [Tkinter documentation](https://docs.python.org/3/library/tkinter.html)
3. [tkinter.messagebox documentation](https://docs.python.org/3/library/tkinter.messagebox.html)
