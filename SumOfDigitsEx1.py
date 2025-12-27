#Program for accepting a Number and Its Digits sum
num = int(input("Enter a Number: "))
if(num<=0):
    print("{} is Invalid Input")
else:
    ds=0
    for d in str(num):
        ds=ds+int(d)
    else:
        print("SumOfDigits({})={}".format(num,ds))