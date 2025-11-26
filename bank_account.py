class Bankaccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("insufficient funds")

    def check_balance(self):
        return self.balance

    def account_info(self):
        return self.account_holder, self.balance


account = Bankaccount("alice", 1000)
account.deposit(500)
account.withdraw(200)

print(account.check_balance())   
print(account.account_info())


            
                    
                
            
        
