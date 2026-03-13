class BankAccount:
    """This the Parent class both for SavingsAccount and CheckingAccount classes.
    it has all the main methods to create object of this class, i.e. account in bank"""
    def __init__(self, account_number: str):
        self._account_number = account_number
        self._balance = 0.0

    def deposit(self, amount: float):
        """a method that takes in amount and assigns it to variable balance"""
        if amount > 0:
            self._balance+=amount
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount: float):
        """a method to check money withdrawal"""
        if amount > 0 and self._balance >= amount:
            self._balance -= amount
        else:
            print("Invalid amount or Insufficient funds")
    
    def get_balance(self):
        """a method that will show balance amount"""
        return self._balance
    
    def get_account_number(self):
        """a method to show accound number"""
        return self._account_number
    
    def __str__(self):
        """a method to report account state"""
        return f"Bank Account[{self._account_number}, balance={self._balance:.1f}]"
    

