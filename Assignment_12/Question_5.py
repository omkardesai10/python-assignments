def PrintNums(Num):
    for i in range(Num, 0, -1):
        print(i)

def main():
    No = int(input("Enter a number: "))

    PrintNums(No)

if __name__ == "__main__":
    main()