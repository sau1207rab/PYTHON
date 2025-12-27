#Program for Finding Max and Min from List of Values
n = int(input("Enter How Many Values You Have: "))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    lst = [] #Adding dyanamic values to list
    for i in range(1,n+1):
        val = float(input("Enter the values: ".format(i)))
        lst.append(val)
    else:
        max = lst[0]
        min = lst[0]
        for val in lst:
            if(val>max):
                max = val
            if(val<min):
                min = val
        else:
            print("Given values = {}".format(lst))
            print("Max value = {}".format(max))
            print("Min value = {}".format(min))