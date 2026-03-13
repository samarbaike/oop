from bank_account import BankAccount

class CheckingAccount(BankAccount):
    """This class acts as a child class of BankAccount class, it inherits accoun_number & balance
attributes add its own overdraft_limit, changes the original withdraw() method to so 
that it checks if withdrawing prompted amount will cross
the overdraft_limit.with the help method __str__ reports state of account
"""
    def __init__(self, account_number: str, overdraft_limit: float):
        super().__init__(account_number)
        self._overdraft_limit=overdraft_limit
    
    def withdraw(self, amount):
        """overriding method withdraw of BankAccount class by adding additional specs for
        condition"""
        if self._balance-amount >= -self._overdraft_limit and amount>0:
            self._balance -= amount
        else:
            print("Overdraft limit exceeded")

    def __str__(self):
        """an overriden method to report account state"""
        return f"CheckingAccount[{self._account_number}, balance={self._balance}, overdraftLimit={self._overdraft_limit}]"
    

