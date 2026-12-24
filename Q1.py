# write a program which accepts length and width of rectangle and prints area


def AreaRectangle(Length, Width):
    Result = Length * Width
    return Result

def main():
    value1 = int(input("Enter Length: "))
    value2 = int(input("Enter Width: "))

    Result = AreaRectangle(value1, value2)

    print("Area of Rectangle is:", Result)

if __name__ == "__main__":
    main()