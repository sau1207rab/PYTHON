#Program for Calculting Sum of Two Numbers by using Functions
def sumop(a,b):
    c = a + b
    print("sum({},{})={}".format(a,b,c))
#Main Program
a = float(input("Enter First Value: "))
b = float(input("Enter Second Value: "))
sumop(a,b)