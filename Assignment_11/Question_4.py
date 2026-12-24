def PrintReverse(Num):
    Reverse = 0

    while(Num != 0):
        Digit = Num % 10
        Reverse = Reverse * 10 + Digit
        Num = Num // 10

    return Reverse

def main():
    No = int(input("Enter a number: "))

    Ans = PrintReverse(No)

    print("Reverse of number: ",Ans)

if __name__ == "__main__":
    main()