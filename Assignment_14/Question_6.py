ChkOdd = lambda No : (No % 2 != 0)

def main():
    No = int(input("Enter a number: "))

    Result = ChkOdd(No)

    if(Result == True):
        print("The number is Odd")
    else:
        print("The number is Even")

if __name__ == "__main__":
    main()