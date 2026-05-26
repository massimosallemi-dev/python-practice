def odds_and_evens(n):
    n = int(input('Write a number:'))
    if n % 2 == 0:
        return 'Even'
    else:
        return 'Odd'
print(odds_and_evens('n'))