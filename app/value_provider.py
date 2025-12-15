import random
from app.random_number import get_random_numbers

def get_ops() -> list:
    return list({
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "/": lambda x, y: x / y,
    "*": lambda x, y: x * y
}.items())

def get_x_and_y(lvl: int, operation: str) -> tuple[int, int]:
    x, y = get_random_numbers(lvl, operation)
    if operation == '-':
        return _get_subtraction_vals(x, y)
    elif operation == '/':
        return _get_division_vals(x, y)
    else:
        return x, y


def _get_subtraction_vals(x: int, y: int) -> tuple[int, int]:
    if x < y:
        x, y = y, x
    return x, y

def _get_division_vals(rand_x: int, rand_y: int) -> tuple[int, int]:
    if rand_x < rand_y:
        rand_x, rand_y = rand_y, rand_x
    rand_x = rand_y * (rand_x // rand_y)
    return rand_x, rand_y