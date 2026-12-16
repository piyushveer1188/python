import arithmatic as AR
import arithmatic as AR
def main():
        Value1 = int(input("Enter first Number :"))
        Value2 = int(input("Enter second Number :"))

        Ans = AR.Addition(Value1 , Value2)   #return value

        print("Addition is :", Ans)


        Ans = AR.Subtraction(Value1 , Value2)   #return value

        print("Subtraction is :", Ans)

if __name__ == "__main__":
        main()