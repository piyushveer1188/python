def Area(radius,PI):
    Result = None
    Result = PI*radius*radius
    return Result
def main():
    ans =Area(10.5,3.14)
    print(ans)

    ans =Area(3.14,10.5)
    print(ans)

if __name__ == "__main__":
    main()