#Program for Reading List of Values and Display
n = int(input("Enter How Many Values You Have: "))
lst = []
for i in range(1, n+1):
    val = float(input("Enter the values: "))
    lst.append(val)
print(lst)
max = lst[0]
min = lst[0]
for val in lst:
    if(val>max):
        max = val
    if(val<min):
        min = val
print("Maximum Values: {}".format(max))
print("Minimum Values: {}".format(min))