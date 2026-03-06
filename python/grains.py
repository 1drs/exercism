def square(number):
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)

def total():
    hasil = 0
    for n in range(1, 65):
        hasil += square(n)
    return hasil
