from function import add, sub, mul, div

def calculator():
    while True:
        print('1. Addition')
        print('2. Subtraction')
        print('3. Multiplication')
        print('4. Division')
        print('5. Exit')
        choice = int(input('Enter your choice of calculation: '))
        if choice in [1, 2, 3, 4]:
            x = float(input('Enter first number: '))
            y = float(input('Enter second number: '))
            if choice == 1:
                add(x, y)
            elif choice == 2:
                sub(x, y)
            elif choice == 3:
                mul(x, y)
            elif choice == 4:
                div(x, y)
        elif choice == 5:
            print('Exit program.')
            break
        else:
            print('Invalid choice.')