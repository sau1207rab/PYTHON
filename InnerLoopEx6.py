#program for generating Mul tables for 1 to n where n is +ve
n = int(input("Enter How many Multiple Tables You want: "))
if(n<=0):
    print("{} is Invalid".format(n))
else:
    for i in range(1,n+1): #Inner Loop--Supply the number
        print("-"*50)
        print("Multiple Table for: {}".format(n))
        print("-"*50)
        for i in range(1,11): #inner loop--generates mul table for number supplied by outer loop
            print("\t{} x {} = {}".format(n,i,n*i))
        else:
            print("-"*50)