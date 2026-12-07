dividend = int(input('Please enter dividend: '))
divisor = int(input('Please enter divisor: '))
try:
    print(f'{dividend}/{divisor} = {dividend/divisor}')
except ZeroDivisionError:
    print('Cannot divide by zero')
