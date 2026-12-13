Age =int(input("Enter your Age :"))

if((Age >= 0) and (Age <= 10)):
    print("ticket Price : Free")
elif((Age >= 11) and (Age <= 40)):
    print("ticket Price : 1000")
elif((Age >= 41) and (Age <= 65)):
    print("ticket Price : 700")
else:
    print("ticket Price : 500")    