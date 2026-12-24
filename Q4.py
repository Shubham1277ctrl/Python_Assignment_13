# Write a program which acccepts one number and prints binary equivalent 


def Binary(No):
    Result = ""

    while No > 0:
        Rem = No % 2
        Result = str(Rem) + Result
        No = No // 2

    return Result

def main():
    value = int(input("Enter a number: "))

    Ans = Binary(value)

    print("Binary Equivalent:", Ans)

if __name__ == "__main__":
    main()