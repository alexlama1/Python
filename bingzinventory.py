# Bingz Crispy Burger

class Item:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

    def display(self):
        print(self.name, self.quantity)


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self):
        name = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))

        item = Item(name, quantity)
        self.items.append(item)

        print("Item added")

    def view_items(self):
        if len(self.items) == 0:
            print("No items found")

        else:
            for item in self.items:
                item.display()

    def delete_item(self):
        name = input("Enter item name to delete: ")

        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                print("Item deleted")
                return

        print("Item not found")


inventory = Inventory()

while True:
    print("\n--- BINGZ INVENTORY SYSTEM ---")
    print("1. Add Item")
    print("2. View Items")
    print("3. Delete Item")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        inventory.add_item()

    elif choice == "2":
        inventory.view_items()

    elif choice == "3":
        inventory.delete_item()

    elif choice == "4":
        print("Program ended")
        break

    else:
        print("Invalid choice")