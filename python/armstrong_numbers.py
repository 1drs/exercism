def is_armstrong_number(number):
    number = str(number)
    total = 0
    for character in range(1, len(number) + 1):
        total = total + ( int(number[character - 1]) ** len(number) )
    return total == int(number)
