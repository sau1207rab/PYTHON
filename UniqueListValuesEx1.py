#program for accepting List of Values and Obtains Unique Values
n = int(input("Enter the number of values: "))
lst = []
for i in range(1,n+1):
    lst.append(input("Enter {} values: ".format(i)))
    print("Given List of Element {}".format(lst))
ulist = list() #Adding uniques values
for val in lst:
    if val not in ulist:
        ulist.append(val)
print("Unique Value: {}".format(ulist))
            