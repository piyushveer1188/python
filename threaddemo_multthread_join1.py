import time
import multiprocessing

def sumeven(No):
        sum = 0
        print("sumeven thread started...")
        for i in range(2,No,2):
            sum = sum + i

        print("Sum of even element :",sum)

def sumodd(No):
        sum = 0
        print("sumodd thread started...")
        for i in range(1,No,2):
                sum = sum + i

        print("Sum of odd element :",sum)

def main():
    print("main thread started...")
    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=sumeven,args=(90000000,))
    t2 = multiprocessing.Process(target=sumodd,args=(90000000,))
    t1.start()
    t2.start()

    t1.join()
    t2.join()
    end_time = time.perf_counter()

    print(f"The required : {end_time - start_time:.4f}")

    print("main thread termenetion :")

if __name__ == "__main__":
    main()