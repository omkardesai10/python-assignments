def PrintBinary(Num):
    rem = 0

    while(Num != 0):
        rem = Num % 2
        print(rem)
        Num = Num // 2

def main():
    No = int(input("Enter a number: "))

    PrintBinary(No)

if __name__ == "__main__":
    main()