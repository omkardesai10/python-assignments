Divisible = lambda No : (No % 5 == 0)

def main():
    No = int(input("Enter a number: "))

    Result = Divisible(No)

    if(Result == True):
        print(f"The number {No} is divisible by 5")
    else:
        print(f"The number {No} is NOT divisible by 5")

if __name__ == "__main__":
    main()