def ChkVowels(Value):
    if(Value == 'a' or Value == 'e' or Value == 'i' or Value == 'o' or Value == 'u'):
        return True
    else:
        return False

def main():
    Ch = input("Enter a character: ").lower()

    Ans = ChkVowels(Ch)

    if(Ans == True):
        print("The character is a Vowel")
    else:
        print("The character is a Consonant")

if __name__ == "__main__":
    main()