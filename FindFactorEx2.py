def findFactor(n):
    print("Factor of {}".format(n))
    for i in range(1,(n//2)+1):
        if(n%i==0):
            print("\t{}".format(i))
n = int(input("Enter the nuumber to find: "))
findFactor(n)