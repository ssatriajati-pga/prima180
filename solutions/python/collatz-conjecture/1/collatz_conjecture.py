def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    var = 0
    while number != 1:
        if number % 2 == 1:
            number = (number * 3) + 1
        else:
            number = number // 2
        var = var + 1
    return var