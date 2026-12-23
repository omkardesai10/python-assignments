def SumNatural(Value):
    Result = 0
    for i in range(1, Value+1):
        Result = Result + i

    return Result


def main():
    No = int(input("Enter a number: "))

    Ans = SumNatural(No)

    print("Sum of first N natural numbers: ",Ans)

if __name__ == "__main__":
    main()