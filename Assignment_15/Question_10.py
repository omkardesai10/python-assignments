CountEven = lambda num : (num % 2 ==0) 

def main():
    Data = list()

    Size = int(input("Enter the size: "))

    print("Enter the elements: ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    FData = list(filter(CountEven, Data))

    print("Count of even numbers: ",len(FData))       

if __name__ == "__main__":
    main()