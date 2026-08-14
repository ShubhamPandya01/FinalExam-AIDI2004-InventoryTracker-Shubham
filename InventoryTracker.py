# Final Exam AIDI 2004 - Shubham


class InventoryTracker:
    """Inventory tracking system - Final Exam AIDI 2004 - Shubham"""

    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        """Add an item to the inventory, or increase its quantity if it already exists."""
        self.inventory[name] = self.inventory.get(name, 0) + quantity
        return self.inventory[name]