def bigger_number():
    first_number = input('Enter the first number:').strip()
    second_number = input('Enter the second number:').strip()
    if first_number > second_number:
        return f'{first_number} is bigger'
    elif second_number > first_number:
        return f'{second_number} is bigger'
    elif first_number == second_number:
        return 'Numbers are equal'
    else:
        return
print(bigger_number())