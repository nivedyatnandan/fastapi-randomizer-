import random

def generate_single(max_value: int) -> int:
    if max_value <= 0:
        raise ValueError("max_value must be greater than zero")
    return random.randint(1, max_value)

def generate_between(min_value: int, max_value: int) ->int:
    if min_value >= max_value:
        raise ValueError("min_value must be less than max_value")
    return random.randint(min_value, max_value)