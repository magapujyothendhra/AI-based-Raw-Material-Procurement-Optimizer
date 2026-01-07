import tkinter as tk
from tkinter import messagebox

class GroceryItem:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    @property
    def total_price(self):
        return self.quantity * self.price


class GroceryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Grocery Checker")
        self.root.geometry("500x400")

        self.items = []

        # Input fields
        tk.Label(root, text="Item Name").place(x=20, y=20)
        self.name_entry = tk.Entry(root, width=20)
        self.name_entry.place(x=100, y=20)

        tk.Label(root, text="Quantity").place(x=20, y=50)
        self.qty_entry = tk.Entry(root, width=20)
        self.qty_entry.place(x=100, y=50)

        tk.Label(root, text="Price").place(x=20, y=80)
        self.price_entry = tk.Entry(root, width=20)
        self.price_entry.place(x=100, y=80)

        # Add button
        tk.Button(root, text="Add Item", command=self.add_item).place(x=350, y=50)

        # Listbox
        self.listbox = tk.Listbox(root, width=70, height=12)
        self.listbox.place(x=20, y=120)

        # Total label
        self.total_label = tk.Label(root, text="Total Price: ₹0.00", font=("Arial", 12, "bold"))
        self.total_label.place(x=20, y=340)

    def add_item(self):
        name = self.name_entry.get()
        try:
            qty = int(self.qty_entry.get())
            price = float(self.price_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Quantity and Price must be numbers")
            return

        if name == "" or qty <= 0 or price <= 0:
            messagebox.showerror("Error", "Invalid input")
            return

        item = GroceryItem(name, qty, price)
        self.items.append(item)

        self.listbox.insert(
            tk.END,
            f"{item.name} | Qty: {item.quantity} | Price: ₹{item.price} | Total: ₹{item.total_price}"
        )

        self.update_total()

        self.name_entry.delete(0, tk.END)
        self.qty_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

    def update_total(self):
        total = sum(item.total_price for item in self.items)
        self.total_label.config(text=f"Total Price: ₹{total:.2f}")


if __name__ == "__main__":
    root = tk.Tk()
    app = GroceryApp(root)
    root.mainloop()
