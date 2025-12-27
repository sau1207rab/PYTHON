for i in range(1,6): #Outer Loop
    print("*"*50)
    print("Outer Loop: Value of i=", i)
    print("*"*50)
    for j in range(1,4): #Inner loop
        print("\t\tInner loop: Value of j=", j)
    else:
        print("\tOut-off inner loop")
        print("-"*50)
else:
    print("Out-off Outer loop")
    print("*"*50)