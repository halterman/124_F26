dividend = int(input('Please enter dividend: '))
divisor = int(input('Please enter divisor: '))
if divisor != 0:
    print(f'{dividend}/{divisor} = {dividend/divisor}')
else:
    print('Cannot divide by zero')