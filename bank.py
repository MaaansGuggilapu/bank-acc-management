class Bankaccount():
    def __init__(self, Name, Account, IFSC, Balance):
        self.Name = Name
        self.Account = Account
        self.IFSC = IFSC
        self.Balance = Balance

    def bank_details(self):
        print(self.Name, self.Account, self.IFSC, self.Balance)

    def check_balance(self):
        print(self.Balance)

    def deposit(self, amount):
        self.Balance += amount

    def withdraw(self, amount):
        if amount > self.Balance:
            print("Not enough money")
        else:
            self.Balance -= amount


b1 = Bankaccount("Maanas", 543234255, "BOB0293993", 100000)
b1.bank_details()
b1.deposit(400)
b1.check_balance()
b1.withdraw(10000)
b1.check_balance()