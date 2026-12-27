import os
import multiprocessing

def sumeven():
        print("sumeven process started with PID...",os.getpid())
        print("PID of parent of sumeven is :",os.getppid())

def sumodd():
           print("sumodd process started with PID...",os.getpid())
           print("PID of parent of sumodd is :",os.getppid())

  

def main():
    print("main process started with PID...:",os.getpid())
    print("PID od parent process of main process :",os.getppid())
   

    t1 = multiprocessing.Process(target=sumeven)
    t2 = multiprocessing.Process(target=sumodd)
    t1.start()
    t2.start()

    t1.join()
    t2.join()
   

 

    print("main process termenetion :")
   
if __name__ == "__main__":
    main()