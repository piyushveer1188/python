def Area(radius=10.5,PI=3.14):
    result = None
    result = PI*radius*radius
    return result
def main():
    ans=Area()
    print(ans)

    ans=Area(20.5)
    print(ans)

    ans=Area(20.5,7.5)
    print(ans)

if __name__ == "__main__":
    main()