def ChkFactors(Num):
    for i in range(1, (Num+1)):
        if(Num % i == 0):
            print(i)

def main():
    No = int(input("Enter a number: "))

    ChkFactors(No)

if __name__ == "__main__":
    main()