#Program for Demonstrating the need of Variable Length arguments
def varLenArgs(*var):
    if(len(var)==0):
        print("Empty")
    else:
        for val in var:
            print("{}".format(val),end=" ")
        print()
    print("----------------------------------")
varLenArgs(1,2,3,5,4,6,8,7,9)
varLenArgs(12,23,13,32,45,65,98,78)