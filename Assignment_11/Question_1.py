def CheckPrime(Num):
    count = 0
    for i in range(1, Num):
        if(Num % i == 0):
            count = count + 1

    return count

def main():
    No = int(input("Enter a number: "))

    Cnt = CheckPrime(No)

    if(Cnt == 1):
        print(f"Number {No} is a prime number")
    else:
        print(f"Number {No} is NOT a prime number")

if __name__ == "__main__":
    main()