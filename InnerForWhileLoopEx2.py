for i in range(1,6): #Outer loop
    print("*"*50)
    print("Outer loop : Value of i=",i)
    print("*"*50)
    j = 1
    while(j<=3): #inner loop
        print("\t\tInner Loop : Value of i=",j)
        j = j+1
    else:
        i = i + 1
        print("\tOut-off inner loop")
        print("-"*50)
else:
    print("Out-off inner loop")
    print("-"*50)