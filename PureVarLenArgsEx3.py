#Program for Demonstrating the need of Variable Length arguments
def varLenArgs(sno,sname,*TotMarks):
    print("*"*50)
    print("Student Number {}".format(sno))
    print("Student Name {}".format(sname))
    print("*"*50)
    s = 0
    for val in TotMarks:
        print("\tMarks {}".format(val))
        s = s + val
    else:
        print("Total Marks of all subject {}".format(s))
    print("*"*50)

#Main Program
varLenArgs(10,"Saurabh",12,45,65,50,43)