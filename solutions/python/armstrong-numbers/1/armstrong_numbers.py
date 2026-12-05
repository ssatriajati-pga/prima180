def is_armstrong_number(number):
    digits = len(str(number))
    total = sum(int(digit) ** digits for digit in str(number))
    if number == total:
        return True
    else:
        return False