class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.__name = name
        self.__account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Summani musbat kiriting.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Yaroqsiz miqdor.")

    def get_balance(self):
        return self.__balance


class PremiumAccount(BankAccount):
    def __init__(self, name, account_number, balance=0, discount_rate=0.02):
        super().__init__(name, account_number, balance)
        self.__discount_rate = discount_rate

    def apply_discount(self, amount):
        discount = amount * self.__discount_rate
        return amount - discount


# Test
acc = PremiumAccount("Ali", "12345", 1000)
acc.deposit(500)
print(acc.get_balance())  # 1500
