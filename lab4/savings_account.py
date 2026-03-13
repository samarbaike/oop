from bank_account import BankAccount

class SavingsAccount(BankAccount):
    """This class is child class of BankAccount, it inherits account_number and balance,
adds its own interest_rate, with the help of method add_interest increases amount of 
balance with interest rate. Besides, it overrides original method withdraw() to checking
if withdrawing specific amount won't dropbalance below 100, and responds accordingly. 
In the end reporst account state"""
    def __init__(self, account_number: str, interest_rate: float):
        super().__init__(account_number)
        self._interest_rate = interest_rate
    
    def withdraw(self, amount):
        """overriding original method withdraw() of BankAccount class"""
        if (self._balance-amount) >= 100 and amount > 0:
            self._balance = self._balance - amount
        else:
            print("There should be 100 balance, in case of withdrawal this amount it drops down from 100")

    def add_interest(self):
        """a new method that increases the intereset rate"""
        self._balance += self._balance*self._interest_rate
    
    def __str__(self):
        """an overriden method that reports account state"""
        return f"SavingsAccount[Bank Account {self._account_number}, balance={self._balance}, interest rate = {int(self._interest_rate*100)}%]"
    
