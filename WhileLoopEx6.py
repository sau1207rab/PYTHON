#Program to find out n factorial number
n = int(input("Enter the Number: "))
if(n<0):
    print("{} is Invalid Input".format(n))
else:
    p = 1
    i = 1
    while(i<=n):
        p = p * i
        i = i + 1
    else:
        print("-"*50)
        print("Factorial({}) = {}".format(n,p))
        print("-"*50)