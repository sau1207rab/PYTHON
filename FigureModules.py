#MAIN PROGRAM
from FigureMenuModule import menu
from CircleModule import area as ca, perimeter as cp
from SquareModule import area as sa, peri as sp
from RectangleModule import area as ra, peri as rp
from Triangle import area as ta, Perimeter as tp
while(True):
    menu()
    ch = input("Enter Your Choice: ")
    if(ch.isdigit()):
        match(int(ch)):
            case 1:
                ca()
                cp()
            case 2:
                sa()
                sp()
            case 3:
                ra()
                rp()
            case 4:
                ta()
                tp()
            case 5:
                print("Thanks for using this program")
                break
            case _:
                print("Your Selection of Operation Wrong--try again")
    else:
        print("Don't Enter alnums,strs and symbols for int choice--try again")