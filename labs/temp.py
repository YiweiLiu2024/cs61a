def improve(update, close, guess=1):
    while not close(guess):
        guess = update(guess)
    return guess


def close(guess):
    return approx_eq(guess*guess, guess)

def update(guess):
    return 1 + 1 / guess

def approx_eq(a, b):
    return abs(a - b) < 1e-6