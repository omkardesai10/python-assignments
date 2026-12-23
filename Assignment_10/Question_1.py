def MultiTable(Value):

    for i in range(1,11):
        Result = Value * i
        print(Result)


def main():
    No = int(input("Enter a number: "))

    MultiTable(No)

if __name__ == "__main__":
    main()