Length = lambda num : len(num) > 5

def main():
    Data = list()

    Size = int(input("Enter the size: "))

    print("Enter the elements: ")
    for i in range(Size):
        no = input()
        Data.append(no)

    FData = list(filter(Length, Data))

    print("The list after filter: ",FData)       

if __name__ == "__main__":
    main()