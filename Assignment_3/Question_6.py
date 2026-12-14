from sys import getsizeof


def main():
    a = 10

    print(type(a))  # <class 'int'>
    print(id(a))    # any random address
    print(getsizeof(a)) # 28

if __name__ == "__main__":
    main()