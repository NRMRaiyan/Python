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


print(User.validate_username("Rafi_123"))
print(User.validate_username("Ra"))
print(User.validate_username("Rafi 123"))