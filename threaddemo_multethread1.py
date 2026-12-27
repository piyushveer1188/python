import time

def sumeven(No):
        SUM = 0
        for i in range(2,No,2):
            SUM = SUM + i

        print("Sum of even element :",SUM)

def sumodd(No):
    SUM = 0
    for i in range(1,No,2):
            SUM = SUM + i

    print("Sum of odd element :",SUM)

def main():
    start_time = time.perf_counter()

    sumeven(900000000)
    sumodd(900000000)

    end_time = time.perf_counter()

    print(f"The required : {end_time - start_time:.4f}")

if __name__ == "__main__":
    main()