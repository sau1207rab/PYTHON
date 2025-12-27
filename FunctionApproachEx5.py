def simpleInt():
    p = float(input("Enter Principle Amount: "))
    t = float(input("Enter Time: "))
    r = float(input("Enter Rate of Interest: "))
    if(p<=0) or (t<=0) or (r<=0):
        return "Invalid Number"
    else:
        si = (p*t*r)/100
        totamt = p + si
        return p,t,r,si,totamt
res = simpleInt()
if(type(res)==str):
    print(res)
else:
    # Here res is an object of <class, tuple>
    print("===========================================")
    print("\t\t\tSimple Interest Calculations")
    print("===========================================")
    print("\t\tPrinciple Amount:{}".format(res[0]))
    print("\t\tTime:{}".format(res[1]))
    print("\t\tRate of Interest:{}".format(res[2]))
    print("\t\tSimple Interest:{}".format(res[3]))
    print("\t\tTotal Amount to Pay:{}".format(res[4]))
    print("===========================================")