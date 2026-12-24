# Write a program which accepts radius of circle and print area of circle 


def Area(Radius, PI=3.14): #Default Argument Use
    Result = PI * Radius * Radius
    return Result

def main():
    value = float(input("Enter Radius: "))

    Ans = Area(value)

    print("Area of Circle:", Ans)

if __name__ == "__main__":
    main()