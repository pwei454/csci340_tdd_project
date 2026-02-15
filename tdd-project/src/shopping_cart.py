"""
Shopping Cart - YOUR TDD IMPLEMENTATION

Instructions:
1. Open tests/test_shopping_cart.py
2. Read Exercise 1
3. Run the test (it will fail - RED)
4. Come back here and write code to make it pass (GREEN)
5. Refactor if needed
6. Move to the next exercise

Remember: Only write enough code to pass the current failing test!
"""

from src.product import Product


class ShoppingCart:
    """
    A shopping cart that holds products and calculates totals.
    
    You will implement this class using TDD.
    Start with the tests in tests/test_shopping_cart.py
    """
    
    def __init__(self):
        """Initialize an empty shopping cart."""
        self._items = []
        self._discount = 0
        self._bulk_discounts = {}

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def item_count(self) -> int:
        return len(self._items)

    def total(self) -> float:
        total = 0.0
        for item in self._items:
            total += item.price
        
        
    def add(self, product, quantity=1):
        for _ in range(quantity):
            self._items.append(product)

    def contains(self, product) -> bool:
        return product in self._items

    def get_quantity(self, product) -> int:
        return sum(1 for item in self._items if item == product)

    def clear(self):
        self._items.clear()

    def remove(self, product, quantity=1):
        if product not in self._items:
            raise ValueError("Product not in cart")

        for _ in range(quantity):
            if product in self._items:
                self._items.remove(product)
            else:
                break

    def apply_discount(self, discount):
        if discount < 0 or discount > 100:
            raise ValueError("Discount must be between 0 and 100")
        self._discount = discount


    def remove_discount(self):
        self._discount = 0

    def set_bulk_discount(self, product, buy_quantity, free_quantity):
        if buy_quantity <= 0:
            raise ValueError("buy_quantity must be > 0")
        if free_quantity < 0:
            raise ValueError("free_quantity must be >= 0")
        
        self._bulk_discounts = [
            (p, rule) for (p, rule) in self._bulk_discounts
            if not (p == product)
        ]
        if free_quantity == 0:
            return

        self._bulk_discounts.append((product, (buy_quantity, free_quantity)))

    def total(self) -> float:
        subtotal = 0.0

        
        unique_products = []
        for item in self._items:
            if not any(item == p for p in unique_products):
                unique_products.append(item)

        
        def find_bulk_rule(prod):
            for rule_prod, rule in self._bulk_discounts:
                if prod == rule_prod:
                    return rule
            return None

        
        for prod in unique_products:
            qty = self.get_quantity(prod)
            rule = find_bulk_rule(prod)

            if rule is None:
                charged_qty = qty
            else:
                buy_q, free_q = rule
                cycle = buy_q + free_q
                full_cycles = qty // cycle
                remainder = qty % cycle
                charged_qty = full_cycles * buy_q + min(remainder, buy_q)

            subtotal += charged_qty * prod.price

        
        discounted_total = subtotal * (1 - self._discount / 100)
        return round(discounted_total, 2)

    def __str__(self) -> str:
        if not self._items:
           return "Shopping Cart is empty."

    
        unique_products = []
        for item in self._items:
            if not any(item == p for p in unique_products):
                unique_products.append(item)

        lines = []
        for product in unique_products:
            qty = self.get_quantity(product)
            lines.append(f"{product.name} x {qty} @ ${product.price:.2f}")

        lines.append(f"Total: ${self.total():.2f}")

        return "\n".join(lines)
    
    def __iter__(self):
         return iter(self._items)
    # TODO: Add methods as required by the tests
    # Remember: Only add a method when a test requires it!
