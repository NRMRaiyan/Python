#(A) Student Results
class Student:
    def __init__(self, name, student_id, marks):
        # Validate marks before storing the student data
        if not isinstance(marks, (int, float)) or isinstance(marks, bool):
            raise ValueError("Marks must be numeric")

        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100")

        self.name = name
        self.student_id = student_id
        self.marks = marks

    def get_grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def __str__(self):
        return (
            f"Name: {self.name}, "
            f"ID: {self.student_id}, "
            f"Marks: {self.marks}, "
            f"Grade: {self.get_grade()}"
        )


# Testing the Student class
student1 = Student("Rafi", "101", 85)
student2 = Student("Nila", "102", 47)

print(student1)
print(student2)


#(B) Student Wallet - Bank Account
class BankAccount:

    # Class variable
    bank_name = "Campus Bank"

    def __init__(self, account_holder, opening_balance):

        if (not isinstance(opening_balance, (int, float))
                or isinstance(opening_balance, bool)):
            raise ValueError("Opening balance must be numeric")

        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")

        self.account_holder = account_holder
        self._balance = opening_balance

    def deposit(self, amount):

        if (not isinstance(amount, (int, float))
                or isinstance(amount, bool)):
            raise ValueError("Deposit amount must be numeric")

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self._balance += amount

    def withdraw(self, amount):

        if (not isinstance(amount, (int, float))
                or isinstance(amount, bool)):
            raise ValueError("Withdrawal amount must be numeric")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self._balance:
            raise ValueError("Insufficient balance")

        self._balance -= amount

    def show_balance(self):
        return self._balance


# Testing the BankAccount class

account = BankAccount("Rafi", 1000)

print("Bank:", BankAccount.bank_name)
print("Account Holder:", account.account_holder)

account.deposit(500)
account.withdraw(300)

print("Final Balance:", account.show_balance())

#(C) Staff Hierarchy
class Employee:
    def __init__(self, name, base_salary):
        if (not isinstance(base_salary, (int, float))
                or isinstance(base_salary, bool)):
            raise ValueError("Base salary must be numeric")

        if base_salary < 0:
            raise ValueError("Base salary cannot be negative")

        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def summary(self):
        return (
            f"Name: {self.name}, "
            f"Role: {self.__class__.__name__}, "
            f"Salary: {self.calculate_salary()}"
        )


# Child class: Developer
# Inheritance: Developer inherits from Employee
class Developer(Employee):
    def __init__(self, name, base_salary, bonus):
        if (not isinstance(bonus, (int, float))
                or isinstance(bonus, bool)):
            raise ValueError("Bonus must be numeric")

        if bonus < 0:
            raise ValueError("Bonus cannot be negative")

        super().__init__(name, base_salary)
        self.bonus = bonus

    # Method overriding
    def calculate_salary(self):
        return self.base_salary + self.bonus


# Child class: Manager
# Inheritance: Manager inherits from Employee
class Manager(Employee):
    def __init__(self, name, base_salary, allowance):
        if (not isinstance(allowance, (int, float))
                or isinstance(allowance, bool)):
            raise ValueError("Allowance must be numeric")

        if allowance < 0:
            raise ValueError("Allowance cannot be negative")

        super().__init__(name, base_salary)
        self.allowance = allowance

    # Method overriding
    def calculate_salary(self):
        return self.base_salary + self.allowance


# Driver code for Part (C)

employee1 = Employee("Rafi", 25000)
employee2 = Developer("Nila", 30000, 5000)
employee3 = Manager("Karim", 40000, 10000)

# Polymorphism: different employee objects in one list
employees = [employee1, employee2, employee3]

for employee in employees:
    print(employee.summary())

#(D) Book Collections and Borrowing

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self._available = True

    def is_available(self):
        return self._available

    def borrow(self):
        if self._available:
            self._available = False
            return True

        return False

    def return_book(self):
        if not self._available:
            self._available = True
            return True

        return False

    def __str__(self):
        if self._available:
            status = "Available"
        else:
            status = "Borrowed"

        return (
            f"Title: {self.title}, "
            f"Author: {self.author}, "
            f"Status: {status}"
        )


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        # Reject duplicate titles (case-sensitive)
        for existing_book in self.books:
            if existing_book.title == book.title:
                raise ValueError("A book with this title already exists")

        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title == title:
                return book.borrow()

        return False

    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                return book.return_book()

        return False

    def list_available_books(self):
        available_books = []

        for book in self.books:
            if book.is_available():
                available_books.append(book)

        return available_books


# Driver code for Part (D)

book1 = Book("Python Basics", "John")
book2 = Book("Java Programming", "David")

library = Library()

library.add_book(book1)
library.add_book(book2)

print("\nAll Available Books:")

for book in library.list_available_books():
    print(book)


# Borrow the same book twice
print("\nBorrowing Python Basics:")

print("First attempt:", library.borrow_book("Python Basics"))
print("Second attempt:", library.borrow_book("Python Basics"))

# Return the book
print("Returning book:", library.return_book("Python Basics"))

# Check availability
print("Is Python Basics available?", book1.is_available())


# Check available books again
print("\nAvailable Books After Returning:")

for book in library.list_available_books():
    print(book)


# Test unknown book
print("\nUnknown Book Test:")
print("Borrow unknown book:", library.borrow_book("C++ Basics"))
print("Return unknown book:", library.return_book("C++ Basics"))


# Test duplicate book
print("\nDuplicate Book Test:")

try:
    library.add_book(Book("Python Basics", "Another Author"))
except ValueError as e:
    print("Duplicate rejected:", e)


#(E) Demonstration and Design Comments

print("\n========== STUDENT RESULTS ==========")

# Create two students
student1 = Student("Rafi", "101", 85)
student2 = Student("Nila", "102", 47)

print(student1)
print(student2)

# Test boundary marks: 50, 60, 70, 80
print("\nBoundary Marks Testing:")

boundary_marks = [50, 60, 70, 80]

for mark in boundary_marks:
    test_student = Student("Test Student", "999", mark)
    print("Marks:", mark, "Grade:", test_student.get_grade())

# STUDENT WALLET
print("\n========== STUDENT WALLET ==========")

# Use a student's name as the account holder
account = BankAccount(student1.name, 1000)

print("Bank Name:", BankAccount.bank_name)
print("Account Holder:", account.account_holder)
print("Opening Balance:", account.show_balance())

# Valid transactions
account.deposit(500)
account.withdraw(300)

print("Final Balance:", account.show_balance())

# Test invalid transactions
print("\nInvalid Transaction Testing:")

try:
    account.deposit(0)
except ValueError as e:
    print("Zero deposit rejected:", e)

try:
    account.withdraw(-200)
except ValueError as e:
    print("Negative withdrawal rejected:", e)

try:
    account.withdraw(2000)
except ValueError as e:
    print("Overdraw rejected:", e)


# Balance should remain unchanged
print("Balance after rejected transactions:", account.show_balance())


# STAFF HIERARCHY
print("\n========== STAFF SALARIES ==========")

# Create one object of each employee class
employee1 = Employee("Rahim", 25000)
developer1 = Developer("Karim", 30000, 5000)
manager1 = Manager("Hasan", 40000, 10000)

# Polymorphism: different employee objects in one list
employees = [employee1, developer1, manager1]

for employee in employees:
    print(employee.summary())

# BOOK COLLECTION AND BORROWING
print("\n========== LIBRARY SYSTEM ==========")

# Create two books
book1 = Book("Python Basics", "John")
book2 = Book("Java Programming", "David")

# Create library and add books
library = Library()

library.add_book(book1)
library.add_book(book2)

print("\nAvailable Books:")

for book in library.list_available_books():
    print(book)


# Borrow the same book twice, then return it
print("\nBorrowing and Returning:")

print("First borrowing attempt:",
      library.borrow_book("Python Basics"))

print("Second borrowing attempt:",
      library.borrow_book("Python Basics"))

print("Returning the book:",
      library.return_book("Python Basics"))

print("Is Python Basics available?",
      book1.is_available())


# Display available books again
print("\nAvailable Books After Returning:")

for book in library.list_available_books():
    print(book)