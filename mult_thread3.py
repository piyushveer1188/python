# Parallel processing
import threading

def Add(a,b):
    Ans =a+b
    print("Addition is :",Ans)

def sub(a,b):
    Ans = a-b
    print("substration is :",Ans)

def main():
    print("main thread started :")

    t1 = threading.Thread(target=Add,args=(11,10,))
    t2 = threading.Thread(target=sub,args=(11,10,))

    t1.start()
    t2.start()
    
    print("main thread termination")
if __name__ == "__main__":
    main()