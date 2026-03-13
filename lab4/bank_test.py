from checking_account import CheckingAccount
from savings_account import SavingsAccount

savings1 = SavingsAccount(account_number="SA-2343",interest_rate=0.02)
savings1.deposit(amount=200)
savings1.withdraw(amount=150.0)
savings1.withdraw(amount=400.0)
savings1.add_interest()
print(savings1, f"\n")

savings2 = SavingsAccount(account_number="DKF-231",interest_rate=0.12)
savings2.deposit(amount=200)
savings2.withdraw(amount=150.0)
savings2.withdraw(amount=400.0)
savings2.add_interest()
print(savings2, f"\n")


checking1 = CheckingAccount(account_number="KSD-6332", overdraft_limit=300)
checking1.deposit(amount=200)
checking1.withdraw(amount=150.0)
checking1.withdraw(amount=400.0)
print(checking1, f"\n")


checking2 = CheckingAccount(account_number="DWE-12", overdraft_limit=500)
checking2.deposit(amount=200)
checking2.withdraw(amount=150.0)
checking2.withdraw(amount=400.0)
print(checking2, f"\n")

"""4 different objects tested, code working as it should✅✅✅"""