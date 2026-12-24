Square = lambda no : no * no


def main():

    Data = list()

    Size = int(input("Enter the size: "))

    print("Enter the elements :")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    MData = list(map(Square, Data))

    print("The list with square of each number: ",MData)

if __name__ == "__main__":
    main()