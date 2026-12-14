def Addition(No1,No2):
    Result = 0
    Result = No1 + No2 
    return Result

def Subtraction (No1,No2):
    Result = 0
    Result = No1 - No2
    return Result

def main():
        Value1 = int(input("Enter first Number :"))
        Value2 = int(input("Enter second Number :"))

        Ans = Addition(Value1 , Value2)   #return value

        print("Addition is :", Ans)


        Ans = Subtraction(Value1 , Value2)   #return value

        print("Subtraction is :", Ans)

if __name__ == "__main__":
        main()