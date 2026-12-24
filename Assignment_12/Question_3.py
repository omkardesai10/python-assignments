def Addition(Num1, Num2):
    return (Num1 + Num2) 

def Subtraction(Num1, Num2):
    return (Num1 - Num2)

def Multiplication(Num1, Num2):
    return (Num1 * Num2)

def Division(Num1, Num2):
    return (Num1 / Num2)

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Ans1 = Addition(No1, No2)
    Ans2 = Subtraction(No1, No2)
    Ans3 = Multiplication(No1, No2)
    Ans4 = Division(No1, No2)

    print("Addition: ",Ans1)
    print("Subtraction: ",Ans2)
    print("Multiplication: ",Ans3)
    print("Division: ",Ans4)

if __name__ == "__main__":
    main()