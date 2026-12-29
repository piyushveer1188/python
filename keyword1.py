# keyword arguments

def Display(name,marks,age):
    print("Student name :", name)
    print("Student marks :",marks)
    print("Student age :",age)
def main():
    Display(age = 34,name="piyush",marks=78.90)
    # Display(Name="Pooja",age=36,90.39) not allowed

if __name__ == "__main__":
    main()