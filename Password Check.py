def pass_check():
    password = input('Enter your Password:').strip()
    if password == 'python123':
        return 'Access granted'
    else:
        return 'Access denied'
print(pass_check())