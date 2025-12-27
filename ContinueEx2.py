#Program for accepting List of Numerical values and Find only +Ve Values
n = int(input("Enter How Many Values You Have: "))
lst = []
for i in range(1,n+1):
    lst.append(float(input("Enter {} values: ".format(i))))
print("Given List Of ELement: ",lst)
print("="*50)
pslist = []
for val in lst:
    if(val<=0):
        continue
    pslist.append(val)
print("="*50)
print("List of positive values: ",pslist)