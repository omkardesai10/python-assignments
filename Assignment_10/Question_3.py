def Factorial(Value):
    Result = 1
    for i in range(Value, 1, -1):
        Result = Result * i

    return Result


def main():
    No = int(input("Enter a number: "))

    Ans = Factorial(No)

    print(f"Factorial of {No} is: ",Ans)

if __name__ == "__main__":
    main()