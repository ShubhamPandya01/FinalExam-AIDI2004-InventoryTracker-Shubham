# Final Exam AIDI 2004 - Shubham


class InventoryTracker:
    """Inventory tracking system - Final Exam AIDI 2004 - Shubham"""

    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        """Add an item to the inventory, or increase its quantity if it already exists."""
        self.inventory[name] = self.inventory.get(name, 0) + quantity
        return self.inventory[name]

    def updateStock(self, item_name, new_quantity):
        """
        Update the stock level of an existing item to a new quantity.
        Returns the updated quantity, or None if the item does not exist.
        """
        if item_name not in self.inventory:
            print(f"Item '{item_name}' not found in inventory.")
            return None
        self.inventory[item_name] = new_quantity
        return self.inventory[item_name]