#Class
from abc import ABC,abstractmethod

class BankAccount(ABC):
    def __init__(self,accno,name,balance):
        self.accno=accno
        self.name=name
        self.__balance= balance
    
    def get_balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f'Amount Deposited. New balance : {self.__balance}')
        else:
            print('Invalid Deposit Amonut')
    
    @abstractmethod
    def withdraw(self,amount):
        pass

class SavingsAccount(BankAccount):
    def __init__(self, accno, name, balance):
        super().__init__(accno, name, balance)
        
    def withdraw(self,amount):
        if amount<=self.get_balance() and amount>0:
            new_balance=self.get_balance()-amount
            print(f'New Balance:{new_balance}')
        else:
            print('Insufficient Balance')

class CurrentAccount(BankAccount):
    def __init__(self, accno, name, balance,overdraft_limit=5000):
        super().__init__(accno, name, balance)
    
    def withdraw(self, amount):
        # return super().withdraw(amount)
        if amount<=self.get_balance()+self.overdraft_limit:
            new_balance=self.get_balance()-amount
            print(f'New Balance:{new_balance}')
        else:
            print('Withdraw exceed, Over draft limit!')

savings=SavingsAccount('S001','Shobana',10000)
current=CurrentAccount('S002','Arun',15000)
savings.deposit(4000)
savings.withdraw(3000)

        
    
        

    

