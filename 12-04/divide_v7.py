try:
    dividend = input('Please enter dividend: ')
    print('The third character is', dividend[2])
    num = int(dividend)
    divisor = int(input('Please enter divisor: '))
    print(f'{dividend}/{divisor} = {num/divisor}')
except ValueError:
    print('Invalid integer provided')
except ZeroDivisionError:
    print('Cannot divide by zero')
except:
    print('Some kind of error occurred')