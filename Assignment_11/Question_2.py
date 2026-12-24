def CountDigits(Num):
    count = 0

    while(Num != 0):
        Digit = Num % 10
        count = count + 1
        Num = Num // 10

    return count

def main():
    No = int(input("Enter a number: "))

    Cnt = CountDigits(No)

    print("Count of digits: ",Cnt)

if __name__ == "__main__":
    main()