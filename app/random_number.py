import random

# level -> operation -> x: min value, max value, y: min value, max value
hm = {
    1: {
        "+": [(1, 10), (1, 10)],
        "-": [(1, 10), (1, 10)],
        "*": [(1, 10), (1, 10)],
        "/": [(1, 10), (1, 10)],
    },
    2 : {
        "+": [(11, 100), (11, 100)],
        "-": [(11, 100), (11, 100)],
        "*": [(11, 50), (1, 20)],
        "/": [(50, 100), (1, 20)]
    },
    3: {
        "+": [(100, 1000), (100, 1000)],
        "-": [(100, 1000), (100, 1000)],
        "*": [(20, 100), (20, 100)],
        "*": [(20, 100), (20, 100)]
    }
}


def get_random_numbers(lvl: int, operation: str) -> tuple[int, int]:
    min_max_vals = hm[lvl][operation]
    x_min, x_max = min_max_vals[0][0], min_max_vals[0][1]
    y_min, y_max = min_max_vals[1][0], min_max_vals[1][1]
    x = random.randint(x_min, x_max)
    y = random.randint(y_min, y_max)
    return x, y