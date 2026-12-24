from functools import reduce

Maximum = lambda A,B : A if(A > B) else( B ) 

def main():
    Data = list()

    Size = int(input("Enter the size: "))

    print("Enter the elements: ")
    for i in range(Size):
        no = int(input())
        Data.append(no)

    RData = reduce(Maximum, Data)

    print("The maximum number: ",RData)

if __name__ == "__main__":
    main()