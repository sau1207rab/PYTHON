#Obtaing Sum of postive and negative number
n = int(input("Enter How Many Values You Have: "))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    lst = []
    for i in range(1,n+1):
        lst.append(float(input("Enter {} value: ".format(i))))
    else:
        print("Given list of Element: ",lst)
        pslist = []
        nglist = []
        ps = 0
        ns = 0
        for val in lst:
            if(val>=0):
                pslist.append(val)
                ps = ps + val
            else:
                nglist.append(val)
                ns =  ns + val
        else:
            print("Positive Element List: ",pslist)
            print("Sum of Positive number: {}".format(ps))
            print("Negative Element List: ",nglist)
            print("Sum of Negative number: {}".format(ns))
