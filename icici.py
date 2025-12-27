BankName = "ICICI Bank"
Addr = "Mumbai, India"
PI = 3.14159
E = 2.71828
def simpleInt():
    p = float(input("Enter the Principle Amount: "))
    t = float(input("Enter the Time: "))
    r = float(input("Enter the rate of interest: "))
    si = ( p * t * r )/ 100
    totamt = p + si
    print("*"*50)
    print("\t\tPrincipal amount : {}".format(p))
    print("\t\tTime : {}".format(t))
    print("\t\tRate of Interest : {}".format(r))
    print("\t\tSIMPLE INTEREST : {}".format(si))
    print("\t\tTOTAL AMOUNT TO PAY : {}".format(totamt))
    print("*"*50)