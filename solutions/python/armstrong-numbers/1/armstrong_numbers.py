def is_armstrong_number(number):
    num_of_digits = len(str(number))
    num_to_compare = 0
    for digit in str(number):
        num_to_compare += int(digit)**num_of_digits
    if number == num_to_compare:
        return True
    return False
