def add_multiple (n:int) -> int:
    total = 0
    for i in range(0,n):
        total += int(input("Input a number: "))
    return total

print(add_multiple(5))

def main():
    print("Hello")

if __name__ == "__main__":
    main()