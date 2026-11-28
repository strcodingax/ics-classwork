import math


def main():
    area = triangle_area(3, 3, 3)
    print(f"A triangle with sides 3, 3, 3 has an area of {area}")

    area = triangle_area(3, 4, 5)
    print(f"A triangle with sides 3, 4, 5 has an area of {area}")

    area = triangle_area(7, 8, 9)
    print(f"A triangle with sides 7, 8, 9 has an area of {area}")

    area = triangle_area(5, 12, 13)
    print(f"A triangle with sides 5, 12, 13 has an area of {area}")

    area = triangle_area(10, 9, 11)
    print(f"A triangle with sides 10, 9, 11 has an area of {area}")
    
    area = triangle_area(8, 15, 17)
    print(f"A triangle with sides 8, 15, 17 has an area of {area}")

    area = triangle_area(9, 9, 9)
    # No it was not difficult, because all I had to do was to give three arguments into triangle_area and then set area to the result and print it out.
    print(f"A triangle with sides 9, 9, and 9 has an area of {area}")


def triangle_area(a: int, b: int, c: int) -> float:
    """Calculates a triangles area.
    
    Args:
        a: length of side a
        b: length of side b
        c: length of side c
    
    Returns:
        The area of the triangle
    """
    s = (a + b + c) / 2
    area = math.sqrt(s * (s-a) * (s-b) * (s-c))
    return area
    # ^ after computing the area, "return" it


if __name__ == "__main__":
    main()

# 1
# Yes, they do produce the same output

# 2
# herons_formula_no_function.py has 40 lines, while herons_formula.py has 20 lines.

# 3
# The one with the function was a lot easier to fix because I just had to change the sign once, that being at the triangle_area function. The other one had me changing each and every single case independently,
# which definitely took more time to do than the one with thte funciton.