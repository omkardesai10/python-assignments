def ChkCube(Value):
    return Value * Value * Value
    

def main():
    No = int(input("Enter a number: "))
    
    Ans = ChkCube(No)

    print(f"The cube of {No} is: ",Ans)

if __name__ == "__main__":
    main()