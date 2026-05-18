class Item:
    def __init__(self, name: str, quantity: int = 1):
        self.name = name
        self.quantity = quantity

    def add_quantity(self, amount: int):
        self.quantity += amount

    def remove_quantity(self, amount: int) -> bool:
        if amount > self.quantity:
            return False
        self.quantity -= amount
        return True

    def __repr__(self):
        return f"{self.name} x{self.quantity}" if self.quantity > 1 else self.name