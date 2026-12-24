def ChkPalindrome(Num):
    Reverse = 0

    while(Num != 0):
        Digit = Num % 10
        Reverse = Reverse * 10 + Digit
        Num = Num // 10

    return Reverse

def main():
    No = int(input("Enter a number: "))

    Ans = ChkPalindrome(No)

    if(Ans == No):
        print("The number is a Palindrome")
    else:
        print("The number is NOT a Palindrome")

if __name__ == "__main__":
    main()