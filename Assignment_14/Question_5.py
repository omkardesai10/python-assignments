ChkEven = lambda No : (No % 2 == 0)

def main():
    No = int(input("Enter a number: "))

    Result = ChkEven(No)

    if(Result == True):
        print("The number is Even")
    else:
        print("The number is Odd")

if __name__ == "__main__":
    main()