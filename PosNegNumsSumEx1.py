n = int(input("Enter How Many Values You Have: "))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    lst = []
    for i in range(1,n+1):
        val = float(input("Enter {} value: ".format(i)))
        lst.append(val)
    else:
        print("Given List of Values: ",lst)
        #obtaining and Finding +Ve Elements and their sum
        pslist = []
        ps = 0
        for val in lst:
            if(val<=0):
                continue
            pslist.append(val)
            ps = ps + val
        else:
            print("Positive Elements={}".format(pslist))
            print("Positive Elements Sum={}".format(ps))
        # Obtaining and Finding -Ve Elements and their sum
        nglist = []
        ns = 0
        for val in lst:
            if(val>=0):
                continue
            nglist.append(val)
            ns = ns + val
        else:
            print("Negative Elements={}".format(nglist))
            print("Negative Elements Sum={}".format(ns))
            print("-----------------------------------")