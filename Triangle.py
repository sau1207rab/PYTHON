#This Program is for Triangle Module
def area():
    B = float(input("Enter the Base Value to calculate Area of Triangle: "))
    H = float(input("Enter Height value to calculate Area of Triangle: "))
    ta = (1/2)*(B*H)
    print("\t\tArea of Triangle: {}".format(ta))
def Perimeter():
    print("Enter Three Sides Values: ")
    a,b,c = float(input()),float(input()),float(input())
    pt = a+b+c
    print("\t\tPerimeter of Triangle: {}".format(pt))