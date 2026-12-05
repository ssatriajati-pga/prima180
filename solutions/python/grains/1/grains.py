def square(number):
    if number <= 0 or number > 64:
        raise ValueError("square must be between 1 and 64")
    var = 1
    grains = 1
    while var != number:
        grains = grains * 2
        var = var + 1
    return grains

def total():
    return sum([2 ** number for number in range(64)])