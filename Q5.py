# write a program which accepts marks and display grade 


def CheckGrade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"

def main():
    value = int(input("Enter Marks: "))

    Ans = CheckGrade(value)

    print("Grade:", Ans)

if __name__ == "__main__":
    main()