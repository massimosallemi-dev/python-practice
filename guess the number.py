def find_the_number(secret_number):
    input_number = int(input('Guess the number between 1 and 10: '))
    if input_number > 10:
        return 'too high, try again!'
    elif input_number < 1:
        return 'too low, try again!'
    elif input_number == secret_number:
        return 'Congratulations! You guessed the number!'
    else:
        return 'Sorry, try again!'

print(find_the_number(secret_number=7))
