def mini_calculator():
    first_number = float(input('Enter the first number:'))
    operation = input('Choose the operation (+, -, *, /)').strip()
    second_number = float(input('Enter the second number:'))
    if operation == '+':
        return (first_number + second_number)
    elif operation == '-':
        return (first_number - second_number)
    elif operation == '*':
        return (first_number * second_number)
    elif second_number != 0:
        return (first_number / second_number)
    else:
        print('Invalid operation')
    
result = (mini_calculator())
print(result)
    
