# bank_account.py
# Program to simulate real bank operations using OOP concepts in Python

# 1. Base class
class BankAccount:
    def __init__(self, account_number, holder_name, balance=0):
        # 2. Constructor and attributes (Encapsulation)
        self.__account_number = account_number   # private attribute
        self.__holder_name = holder_name          # private attribute
        self.__balance = balance                  # private attribute

    # 3. Getter methods (Encapsulation)
    def get_account_number(self):
        return self.__account_number

    def get_holder_name(self):
        return self.__holder_name

    def get_balance(self):
        return self.__balance

    # 4. Bank operations
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.__balance}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn ₹{amount}. Remaining balance: ₹{self.__balance}")
        else:
            print("Insufficient balance")

    # Method to be overridden
    def display_account(self):
        print("Bank Account Details")
        print("Account Number:", self.__account_number)
        print("Holder Name:", self.__holder_name)
        print("Balance: ₹", self.__balance)


# 5. Child class using inheritance
class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance, interest_rate):
        super().__init__(account_number, holder_name, balance)
        self.interest_rate = interest_rate

    # 6. Method overriding
    def display_account(self):
        super().display_account()
        print("Interest Rate:", self.interest_rate, "%")

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)
        print("Interest added successfully")


# 7. Creating multiple objects
account1 = BankAccount(101, "Devika", 5000)
account2 = SavingsAccount(102, "Sai", 8000, 5)

# 8. Simulating real bank operations
print("\n--- Account 1 Operations ---")
account1.display_account()
account1.deposit(2000)
account1.withdraw(1000)

print("\n--- Account 2 Operations ---")
account2.display_account()
account2.deposit(3000)
account2.add_interest()
account2.withdraw(2000)
