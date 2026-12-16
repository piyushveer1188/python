from arithmatic import Addition , Subtraction
def main():
        Value1 = int(input("Enter first Number :"))
        Value2 = int(input("Enter second Number :"))

        Ans = Addition(Value1 , Value2)   #return value

        print("Addition is :", Ans)


        Ans = Subtraction(Value1 , Value2)   #return value

        print("Subtraction is :", Ans)

if __name__ == "__main__":
        main()