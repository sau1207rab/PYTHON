p=float(input("Enter principle Amount: "))
t=float(input("Enter Time: "))
r=float(input("Enter Rate of Interest: "))
#Calculate Simple interest and Total amount to pay
si = (p*t*r)/100
totamt=p+si
print("-"*50)
print("\t\tPrinciple Amount:{}".format(p))
print("\t\tTime: {}".format(t))
print("\t\tRate of interest: {}".format(r))
print("\t\tSimple Interest: {}".format(si))
print("\t\tTotal Amount To Pay: ".format(totamt))
print("-"*50)