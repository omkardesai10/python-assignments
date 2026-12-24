def Area(length, width):
    print("Area of rectangle: ",length * width)

def main():
    length = int(input("Enter length: "))
    width = int(input("Enter width: "))

    Area(length, width)

if __name__ == "__main__":
    main()