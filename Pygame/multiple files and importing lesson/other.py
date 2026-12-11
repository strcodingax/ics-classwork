import math


def distance(x1: int, y1: int, x2: int, y2: int) -> float:
    a = x1-x2
    b = y1 -y2
    c = math.sqrt(a**2 + b**2)
    return c



print(__name__)
print("Hello")