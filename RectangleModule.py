#This Program is a Module
def area():
    L = float(input("Enter Length Values for Calculate Area of Rectangle: "))
    B = float(input("Enter the Length Values for Calculating Area of Rectangle: "))
    ra = L*B
    print("\t\tArea of Rectangle: {}".format(ra))
def peri():
    L = float(input("Enter the Length Values for Calculate Perimeter of React: "))
    B = float(input("Enter Breadth Value for Calculate Perimeter of Rectangle: "))
    pr = 2*(L+B)
    print("\t\tPerimeter of Rectangle: {}".format(pr))