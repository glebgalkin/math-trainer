import random
from app.value_provider import get_x_and_y, get_ops

def _get_answer(x: int, operation: str, y: int) -> int:
    _input = input(f"{x} {operation} {y} = ").strip()
    return int(_input)

def run(lvl: int):
    ops = get_ops()
    
    score = 0
    while True:
        print(f"Score: {score}\n")
        i = random.randint(0, len(ops) - 1)
        operation, f = ops[i]
        
        x, y = get_x_and_y(lvl, operation)
        expected_answer = f(x, y)
        answer = _get_answer(x, operation, y)

        if expected_answer == answer:
            score += 1
            continue
        else:
            while expected_answer != answer:
                print("Wrong answer 🥵")
                answer = _get_answer(x, operation, y)