def SumDigits(Num):
    Sum = 0

    while(Num != 0):
        Digit = Num % 10
        Sum = Sum + Digit
        Num = Num // 10

    return Sum

def main():
    No = int(input("Enter a number: "))

    Ans = SumDigits(No)

    print("Sum of digits: ",Ans)

if __name__ == "__main__":
    main()