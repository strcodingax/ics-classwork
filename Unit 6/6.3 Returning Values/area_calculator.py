import math

def main():
        print("Shape Area Calculator version 0.1 (c) 2005 Mitchell Sample Output, Inc. \n")

        while True:
            print("-=" * 14 + "\n")

            print("""1) Triangle
2) Rectangle
3) Square
4) Circle
5) Quit
""")
            shape_to_calculate = int(input("Which Shape: "))

            if shape_to_calculate == 1:

                print("")

                base = float(input("Base: "))
                height = float(input("Height: "))       

                print("")

                area = area_triangle(base,height)
                print(f"The area is {area}")

                print("")

                print("-=" * 14 + "\n")

            if shape_to_calculate == 2:
        
                    print("")
        
                    length = float(input("Length: "))
                    width = float(input("Width: "))       
        
                    print("")
        
                    print(f"The area is {area_rectangle(length,width)}")
        
                    print("")
        
                    print("-=" * 14 + "\n")

            if shape_to_calculate == 3:
        
                    print("")
        
                    side_length = float(input("Side length: "))      
        
                    print("")
        
                    print(f"The area is {area_square(side_length)}")
        
                    print("")
        
                    print("-=" * 14 + "\n")

            if shape_to_calculate == 4:
        
                    print("")
        
                    radius = int(input("Radius: "))
        
                    print("")
        
                    print(f"The area is {area_circle(radius)}")
        
                    print("")
        
                    print("-=" * 14 + "\n")

            if shape_to_calculate == 5:
        
                    print("")
        
                    print("Goodbye.")
                    break

def area_triangle(base: float, height: float) -> float:
       base_times_height = base * height
       return base_times_height / 2

def area_rectangle(length: float, width: float) -> float:
       return length * width

def area_square(side_length: float) -> float:
       return side_length ** 2

def area_circle(radius: int) -> float:
       return math.pi * (radius ** 2)

if __name__ == "__main__":
            main()