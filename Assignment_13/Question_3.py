def PerfectNumber(Num):
    Sum = 0

    for i in range(1, Num):
        if(Num % i == 0):
            Sum = Sum + i

    if(Sum == Num):
        print(f"The number {Num} is a perfect number")
    else:
        print(f"The number {Num} is NOT a perfect number")

def main():
    
    No = int(input("Enter a number: "))

    PerfectNumber(No)

if __name__ == "__main__":
    main()