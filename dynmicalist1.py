def main():
    Data =[]

    size =int(input("Enter the number of element :"))

    print("Please enter the elements:")
    for i in range(size):
        No = int(input())
        Data.append(No)

    print("User enetered data :",Data)

if __name__ == "__main__":
    main()