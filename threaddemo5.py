def SumEven(No):
    sum = 0
    for i in range(2,No,2):
         sum = sum +i
print("Sum of even elements :",sum)

def Sumodd(No):
    sum = 0
    for i in range(1,No,2):
         sum = sum + i

print("Sum of odd elements :", sum)

def main():
    SumEven(900000000)
    Sumodd(900000000)
        
if __name__ == "__main__":
    main()