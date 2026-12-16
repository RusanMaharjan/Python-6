from Functions import createAccount, findAccountByAccountNumber
from ErrorHandle import DepositAmountError, WithdrawAmountError, AccountNotFoundError

# Main Program
def bankApp():
    while True:
        print('\nWelcome to Bank Application')
        print('1. Create Account')
        print('2. Deposit Amount')
        print('3. Withdraw Amount')
        print('4. User Details')
        print('5. Exit')

        choice = int(input('Enter your transaction choice: '))

        if choice == 1:
            print('Create Account.')
            y_n = input('Do you really want to create account (yes / no)?')

            if y_n == 'yes':
                try:
                    createAccount()
                except (DepositAmountError, ValueError) as e:
                    print(f'Error: {e}')
            else:
                print('Continue with your transaction.')
                
        elif choice == 2:
            y_n = input('Do you really want to deposit amount (yes / no)?')

            if y_n == 'yes':
                print('Deposit Amount')

                acc_number = input('Enter your account number: ')
                try:
                    find_acc = findAccountByAccountNumber(acc_number)
                    if find_acc:
                        amount = int(input('Enter your deposit amount: '))
                        find_acc.depositAmount(amount)
                except (AccountNotFoundError, DepositAmountError, ValueError) as e:
                    print(f'Error: {e}')
            else:
                print('Continue with your transaction.')
            
        elif choice == 3:
            y_n = input('Do you really want to withdraw amount (yes / no)?')

            if y_n == 'yes':
                print('Withdraw Amount')
                acc_number = input('Enter your account number: ')
                try:
                    find_acc = findAccountByAccountNumber(acc_number)
                    if find_acc:
                        amount = int(input('Enter your withdraw amount: '))
                        find_acc.withdrawAmount(amount)
                except (AccountNotFoundError, WithdrawAmountError, ValueError) as e:
                    print(f'Error: {e}')
            else:
                print('Continue with your transaction.')

                
        elif choice == 4:
            y_n = input('Do you really want to see user details (yes / no)?')

            if y_n == 'yes':
                print('User Details')
                acc_number = input('Enter your account number: ')
                try:
                    find_acc = findAccountByAccountNumber(acc_number)
                    if find_acc:
                        find_acc.userDetails()
                except AccountNotFoundError as e:
                    print(f'Error: {e}')
            else:
                print('Continue with your transaction')
                
        elif choice == 5:
            print('Thank you for choosing us.')
            break
        else:
            print('Invalid transaction choice. Please enter valid transaction number.')