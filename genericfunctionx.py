def Addition(no1,no2):
    result=None
    result=no1 + no2
    return result

def main():

    ans=Addition(10,11)
    print(ans)

    ans=Addition(10.2,11.5)
    print(ans)

    ans=Addition("Jay", "Ganesh")
    print(ans)
   
if __name__ == "__main__":
    main()