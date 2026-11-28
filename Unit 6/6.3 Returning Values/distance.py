import math

def main():
    # test the formula a bit
    d1 = distance(-2, 1, 1, 5)
    print(f"(-2,1) to (1,5) => {d1}")

    d2 = distance(-2, -3, -4, 4)
    print(f"(-2,-3) to (-4,4) => {d2}")

    print(f"(2,-3) to (-1,-2) => {distance(2, -3, -1, -2)}")

    print(f"(4,5) to (4,5) => {distance(4, 5, 4, 5)}" )


def distance(x1: int, y1: int, x2: int, y2: int) -> float:
    x_difference = x2 - x1
    x_squared = x_difference ** 2

    y_difference = y2 - y1
    y_squared = y_difference ** 2

    sum = x_squared + y_squared

    points_distance = math.sqrt(sum)

    return(points_distance)

if __name__ == "__main__":
    main()