Divisible = lambda num : (num % 3) == 0 and (num % 5) == 0

def main():
    Data = list()

    Size = int(input("Enter the size: "))

    print("Enter the elements: ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    FData = list(filter(Divisible, Data))

    print("The list after filter: ",FData)       

if __name__ == "__main__":
    main()