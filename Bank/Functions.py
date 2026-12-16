from Storage import all_accounts
from Bank import Bank
from ErrorHandle import AccountNotFoundError, DepositAmountError

# Search for user account details using account number
def findAccountByAccountNumber(acc_number):
    for account in all_accounts:
        if acc_number == account._account_number:
            return account
    else:
        raise AccountNotFoundError('Given account number does not match.')


def createAccount():
    name = input('Enter account holder name: ')
    job = input('Enter your job title: ')
    print('NOTE: Initial balance must be more than Rs.100.')
    balance = int(input('Enter your initital balance: '))

    if balance > 100:
        b = Bank(name, job, balance)
        all_accounts.append(b)
        print(f'Account created with name {name} and account number {b._account_number}.')
        print(f'Rs.{balance} has been deposited to A/C no. {b._account_number}.')
    else:
        raise DepositAmountError('Deposit amount must be more than Rs.100.')