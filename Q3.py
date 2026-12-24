# Write a program which accepts one number and checks whether it is perfect number or not 
# Input : 6
# Output : Perfect Number 


def CheckPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"

def main():
    value = int(input("Enter a number: "))

    Ans = CheckPerfect(value)

    print(Ans)

if __name__ == "__main__":
    main()