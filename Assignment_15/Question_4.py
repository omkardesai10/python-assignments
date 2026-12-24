from functools import reduce

Addition = lambda A,B : A + B

def main():
    Data = list()

    Size = int(input("Enter the size: "))

    print("Enter the elements: ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    RData = reduce(Addition, Data)

    print("Addition of all elements: ",RData)

if __name__ == "__main__":
    main()