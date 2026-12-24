NumSquare = lambda No : No * No

def main():
    No = int(input("Enter a number: "))

    Result = NumSquare(No)

    print(f"The square of number {No} is: ",Result)

if __name__ == "__main__":
    main()