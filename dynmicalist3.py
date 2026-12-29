def main():
    Data =[]

    size =int(input("Enter the number of element :"))

    print("Please enter the elements:")
    for i in range(size):
        No = int(input())
        Data.append(No)

    Sum = 0

    for x in Data:
        Sum = Sum + x

    print("Summation is :", Sum)

if __name__ == "__main__":
    main()