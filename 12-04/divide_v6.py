try:
    dividend = int(input('Please enter dividend: '))
    divisor = int(input('Please enter divisor: '))
    print(f'{dividend}/{divisor} = {dividend/divisor}')
except ValueError:
    print('Invalid integer provided')
except ZeroDivisionError:
    print('Cannot divide by zero')