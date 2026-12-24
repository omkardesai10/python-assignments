def Area(radius, PI):

    Result = PI * radius * radius
    print("Area of rectangle: ",Result)

def main():
    
    radius = int(input("Enter radius: "))

    Area(radius, PI = 3.14)

if __name__ == "__main__":
    main()