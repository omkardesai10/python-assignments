def ChkDivisible(Value):
    if((Value % 3 == 0) and (Value % 5 == 0)):
        return True
    else:
        return False
    

def main():
    No = int(input("Enter a number: "))
    
    Ans = ChkDivisible(No)

    if(Ans == True):
        print(f"The number {No} is divisible by 3 and 5")
    else:
        print(f"The number {No} is NOT divisible by 3 and 5")
    

if __name__ == "__main__":
    main()