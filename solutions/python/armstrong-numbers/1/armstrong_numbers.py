def is_armstrong_number(number):
    digits = str(number)
    len_digits = len(digits)
    sum_of_digits = 0
    for digit in digits:
        sum_of_digits += pow(int(digit), len_digits)
    if number == sum_of_digits:
        return  True
    return  False
