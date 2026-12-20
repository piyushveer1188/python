def Area(PI=3.14,radius): #non-default argument error
    result = None
    result = PI*radius*radius
    return result
def main():
    ans=Area(10.5)
    print(ans)

    ans=Area(10.5,7.5)
    print(ans)

    ans=Area(PI=7.5,radius=10.5)
    print(ans)

if __name__ == "__main__":
    main()