def sumop():
    a = float(input("Enter First Value: "))
    b = float(input("Enter Second Value: "))
    c = a + b
    return a,b,c
a,b,res = sumop()
print("sum({},{})={}".format(a,b,res))
print("----------------OR---------------")
res = sumop()
print("sum({},{})={}".format(res[0],res[1],res[2]))
print("----------------OR----------------")
print("Sum({},{})={}".format(res[-3],res[-2],res[-1]))