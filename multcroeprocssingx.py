import os
import multiprocessing
import time
def Sumcube(No):
    Sum = 0

    print("PID is :",os.getpid())
    for i in range(1,No +1):
        Sum = Sum + (i**3)
    return Sum

def main ():
    print("PID of main process is :",os.getppid())
    start_time = time.perf_counter()
    Data =[10000000,20000000,30000000,40000000]
    result =[]
    pobj = multiprocessing.Pool()

    result= pobj.map(Sumcube,Data)

    pobj.close()
    pobj.join()

    end_time = time.perf_counter()

    print(result)

    print(f"time required {end_time-start_time:.4f}")

if __name__ == "__main__":
    main()