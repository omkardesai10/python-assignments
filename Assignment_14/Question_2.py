NumCube = lambda No : No * No * No

def main():
    No = int(input("Enter a number: "))

    Result = NumCube(No)

    print(f"The cube of number {No} is: ",Result)

if __name__ == "__main__":
    main()