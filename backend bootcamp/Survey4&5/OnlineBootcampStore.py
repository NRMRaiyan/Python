#(a) User Accounts and Roles

class User:
    total_users = 0

    def __init__(self, username, email, password):

        # Validate before changing the shared user count
        if not User.validate_username(username):
            raise ValueError("Invalid username")

        self._validate_email(email)

        if not isinstance(password, str) or password == "":
            raise ValueError("Password cannot be empty")

        self.username = username
        self._email = email
        self._password = password

        User.total_users += 1

    @staticmethod
    def validate_username(username):
        if not isinstance(username, str):
            return False

        if len(username) < 3 or len(username) > 20:
            return False

        for char in username:
            if not (char.isalnum() or char == "_"):
                return False

        return True

    @staticmethod
    def _validate_email(email):
        if not isinstance(email, str):
            raise ValueError("Invalid email")

        if any(char.isspace() for char in email):
            raise ValueError("Email cannot contain spaces")

        if email.count("@") != 1:
            raise ValueError("Email must contain exactly one @")

        parts = email.split("@")

        if parts[0] == "":
            raise ValueError("Email must have a username part")

        domain = parts[1]

        if "." not in domain:
            raise ValueError("Email domain must contain a dot")

        if domain.startswith(".") or domain.endswith("."):
            raise ValueError("Invalid email domain")

    def set_email(self, email):
        self._validate_email(email)
        self._email = email

    def get_email(self):
        return self._email

    def check_password(self, password):
        return self._password == password

    def login(self, password):
        return self.check_password(password)

    def change_password(self, old_password, new_password):

        if not self.check_password(old_password):
            return False

        if not isinstance(new_password, str) or new_password == "":
            raise ValueError("New password cannot be empty")

        self._password = new_password
        return True

    @classmethod
    def get_total_users(cls):
        return cls.total_users

    def permissions(self):
        return []

    def __str__(self):
        return (
            f"Username: {self.username}, "
            f"Email: {self._email}, "
            f"Role: {self.__class__.__name__}"
        )

class Customer(User):

    def __init__(self, username, email, password):
        super().__init__(username, email, password)

    def permissions(self):
        return ["browse", "place_order"]


class Admin(User):

    def __init__(self, username, email, password):
        super().__init__(username, email, password)

    def permissions(self):
        return ["browse", "manage_products", "view_orders"]


def show_permissions(user):
    print(user.username, "Permissions:", user.permissions())

# Check the code
print(User.validate_username("Rafi_123"))
print(User.validate_username("Ra"))
print(User.validate_username("Rafi 123"))

# (b) Products and Inventory

class Product:

    def __init__(self, name, price, quantity):

        # Validate product name
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Product name cannot be empty")

        # Validate price
        if (not isinstance(price, (int, float))
                or isinstance(price, bool) or price <= 0):
            raise ValueError("Price must be a positive number")

        # Validate stock quantity
        if (not isinstance(quantity, int)
                or isinstance(quantity, bool) or quantity < 0):
            raise ValueError("Quantity must be a non-negative integer")

        self.name = name
        self.price = price

        # Encapsulation: stock is stored internally
        self._quantity = quantity

    def get_quantity(self):
        return self._quantity

    def reduce_stock(self, amount):

        if (not isinstance(amount, int)
                or isinstance(amount, bool) or amount <= 0):
            raise ValueError("Reduction must be a positive integer")

        if amount > self._quantity:
            raise ValueError("Not enough stock")

        self._quantity -= amount

    def __str__(self):
        return (
            f"Product: {self.name}, "
            f"Price: {self.price}, "
            f"Quantity: {self._quantity}"
        )


class Inventory:

    def __init__(self):
        self.products = []

    def add_product(self, product):

        for existing_product in self.products:
            if existing_product.name == product.name:
                raise ValueError("Product already exists")

        self.products.append(product)

    def show_products(self):

        for product in self.products:
            print(product)

    def find_product(self, name):

        for product in self.products:
            if product.name == name:
                return product

        return None

    def total_inventory_value(self):

        total = 0

        for product in self.products:
            total += product.price * product.get_quantity()

        return total

# (c) Interchangeable Payment Methods

from abc import ABC, abstractmethod

# Abstract parent class
class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

# Child class 1
class CardPayment(PaymentMethod):

    def pay(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Payment amount must be positive")

        print(f"Card payment: Tk. {amount}")
        return True

# Child class 2
class MobileWalletPayment(PaymentMethod):

    def pay(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Payment amount must be positive")

        print(f"Mobile wallet payment: Tk. {amount}")
        return True

# Child class 3
class CashPayment(PaymentMethod):

    def pay(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Payment amount must be positive")

        print(f"Cash payment: Tk. {amount}")
        return True

# Common checkout function
def checkout(payment_method, amount):
    return payment_method.pay(amount)

# (d) Orders and Object Relationships

class OrderItem:

    def __init__(self, product, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        if quantity > product.get_quantity():
            raise ValueError("Not enough stock")

        # Association: OrderItem references an existing Product.
        self.product = product
        self.quantity = quantity

        # Store the product's current price.
        self.unit_price = product.price

    def subtotal(self):
        return self.unit_price * self.quantity
