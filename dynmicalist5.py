def Summation(Valuses):
    
    Sum = 0
    for x in Valuses:
        Sum = Sum + x

    return Sum


def main():
    Data =[]

    size =int(input("Enter the number of element :"))

    print("Please enter the elements:")
    for i in range(size):
        No = int(input())
        Data.append(No)

    Ans = Summation(Data)
    print("Summation is :",Ans)
    

if __name__ == "__main__":
    main()