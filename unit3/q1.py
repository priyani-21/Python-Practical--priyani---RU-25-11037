class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit")
            print("Amount deposited")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdraw")
            print("Amount withdrawn")
        else:
            print("Insufficient balance")

    def display(self):
        print("Name:", self.name)
        print("Balance:", self.__balance)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate(number):
        return len(number) == 10 and number.isdigit()


a = BankAccount("Rahul", 5000)
b = BankAccount("Aman", 3000)

a.deposit(1000)
a.withdraw(500)
a.display()

print("Valid:", BankAccount.validate("1234567890"))
print("Total Accounts:", BankAccount.total_accounts)