def PrintEven(Value):

    for i in range(1,Value+1):
        if(i % 2 == 0):
            print(i)


def main():
    No = int(input("Enter a number: "))

    PrintEven(No)

if __name__ == "__main__":
    main()