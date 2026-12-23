def ChkSquare(Value):
    return Value * Value
    

def main():
    No = int(input("Enter a number: "))
    
    Ans = ChkSquare(No)

    print(f"The square of {No} is: ",Ans)

if __name__ == "__main__":
    main()