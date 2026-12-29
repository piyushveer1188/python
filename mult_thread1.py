#serial processing
def Add(a,b):
    Ans =a+b
    print("Addition is :",Ans)

def sub(a,b):
    Ans = a-b
    print("substration is :",Ans)

def main():
    print("main thread started :")
    Add(11,10)
    sub(11,10)
    print("main thread termination")
if __name__ == "__main__":
    main()