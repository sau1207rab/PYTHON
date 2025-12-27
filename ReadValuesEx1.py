#Program for Reading List of Values and Display
n = int(input("Enter the How many values you have: "))
lst = []
for i in range(1,n+1):
    val = float(input("Enter {} Value: ".format(i)))
    lst.append(val)
print("List of values")
print(lst)