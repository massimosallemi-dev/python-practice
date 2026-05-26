def echoes():
    name_echo = str(input('What is your name?'))
    age_echo = int(input('what is your age?'))
    if age_echo > 1 and age_echo < 100:
        return f'Hello {name_echo} , you will be {age_echo + 5} in 5 years'
    else:
        return 'Invalid age'
    
print(echoes())

