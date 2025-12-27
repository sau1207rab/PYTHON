#Program for calculate Area of Circle
#Accepting the input from KBD
r = float(input("Enter Radius: "))
ac = 3.14*r*r
print("*"*50)
print("\t\tRadius={}".format(r))
print("\t\tArea of Circle = {}".format(ac))
print("------------OR-------------")
print("\t\tArea of circle=%0.2f" %ac)
print("---------------OR----------------")
print("\t\tArea of Circle={} Sq Units".format(round(ac,2)))
print("*"*50)