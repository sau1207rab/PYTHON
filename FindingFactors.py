def findfactors(n):
    if(n<=1):
        print("{} is Invalid Input".format(n))
    else:
        print("Factors of {}".format(n))
        for i in range(1,(n//2)+1):
            if(n%i==0):
                print("\t{}".format(i))
#Main Program
n = int(input("Enter the Number to Find Its Factors: "))
findfactors(n)