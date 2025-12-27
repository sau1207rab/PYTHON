#Main Program
from MulTable import table
from MulExceptions import ZeroError, NegativeNumError
while(True):
    try:
        n = input("Enter a Number of generating Mul Table: ")
        table(n) #Function call
    except ZeroError:
        print("\tDON'T ENTER ZERO FOR MUL TABLE")
    except NegativeNumError:
        print("\tDON'T ENTER -VE NUMBER FOR MUL TABLE")
    except ValueError:
        print("\tDON'T ENTER ALNUMS, STRS AND SYMBOLS FOR MUL TABLE")
    except:
        print("Ops, Something went wrong...")
    else:
        ch = input("Do You want to generate another mul table(Yes/No):")
        if(ch.lower()=="no"):
            print("Thanks for Using This Program")
            break