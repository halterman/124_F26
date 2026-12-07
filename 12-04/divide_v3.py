dividend = input('Please enter dividend: ')
if dividend.isnumeric():
    num = int(dividend)
    divisor = input('Please enter divisor: ')
    if divisor.isnumeric():
        den = int(divisor)
        if den != 0:
            print(f'{dividend}/{divisor} = {num/den}')
        else:
            print('Cannot divide by zero')
    else:
        print('Divisor is not a valid integer')
else:
    print('Dividend is not a valid integer')
