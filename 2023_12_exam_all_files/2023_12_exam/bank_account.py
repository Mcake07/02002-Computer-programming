class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount >= 0: self.balance += amount

    def withdraw(self, amount):
        if amount >= 0: 
            if amount <= self.balance: 
                self.balance -= amount
                return amount
            else: return 0

    def get_balance(self):
        return self.balance


class OverdraftAccount(BankAccount):

    def __init__(self, balance, overdraft_limit):
        self.overdraft_limit = overdraft_limit
        super().__init__(balance)

    def withdraw(self, amount):
        if amount >= 0:
            if amount <= self.balance + self.overdraft_limit:
                self.balance -= amount
                return amount
            else: return 0