import random
from ErrorHandle import DepositAmountError, WithdrawAmountError


class Bank:
    def __init__(self, name, job_title, initital_balance):
        self.__name = name
        self.__job_title = job_title
        self.__initial_balance = initital_balance
        self._account_number = "".join(str(random.randint(0, 9)) for i in range(16))

    # deposit function
    def depositAmount(self, amount):
        if amount > 100:
            self.__initial_balance += amount
            print(f'Rs.{amount} has been deposited to A/C no. {self._account_number}.')
            print(f'Available Balance: Rs.{self.__initial_balance}.')
        else:
            raise DepositAmountError('Deposit amount must be more than Rs.100.')

    # withdraw function
    def withdrawAmount(self, amount):
        if amount < self.__initial_balance:
            self.__initial_balance -= amount
            print(f'Rs.{amount} has been withdrawn from A/C no. {self._account_number}.')
            print(f'Available Balance: Rs.{self.__initial_balance}.')
        else:
            raise WithdrawAmountError('Withdraw amount must be less than available balance.')

    def userDetails(self):
        print(f'Account Holder Name: {self.__name}')
        print(f'Account Number: {self._account_number}')
        print(f'Account Initital Balance: Rs.{self.__initial_balance}')
        print(f'Customers Job Title: {self.__job_title}')