from FigureMenuModule import menu
import CircleModule, RectangleModule, SquareModule, Triangle
from SubFigMenu import submenu
while(True):
    menu()
    ch = input("Enter Your Choice: ")
    if(ch.isdigit()):
        match(int(ch)):
            case 1:
                while(True):
                    submenu("CIRCLE")
                    ch1 = input("Enter Your Choice: ")
                    match(ch1.upper()):
                        case "A":
                            CircleModule.area()
                        case "P":
                            CircleModule.perimeter()
                        case "M":
                            break
                        case _:print("Your Selection of Sub Menu Operation--Wrong Try Again")
            case 2:
                while(True):
                    submenu("SQUARE")
                    ch1 = input("Enter Your Choice: ")
                    match(ch1.upper()):
                        case "A":
                            SquareModule.area()
                        case "P":
                            SquareModule.peri()
                        case "M":
                            break
                        case _:
                            print("Your Selection of Sub Menu Operation--wrong try again")
            case 3:
                while(True):
                    submenu("RECTANGLE")
                    ch1 = input("Enter Your Choice: ")
                    match(ch1.upper()):
                        case "A":
                            RectangleModule.area()
                        case "P":
                            RectangleModule.peri()
                        case "M":
                            break
                        case _:
                            print("Your Selection of Sub Menu Operation--wrong try again")
            case 4:
                while(True):
                    submenu("TRIANGLE")
                    ch1 = input("Enter Your Choice: ")
                    match(ch1.upper()):
                        case "A":
                            Triangle.area()
                        case "P":
                            Triangle.Perimeter()
                        case "M":
                            break
                        case _:
                            print("Your Selection of Sub Menu Operation-Wrong try again")
            case 5:
                print("Thanks for this program")
                break
            case _:
                print("Your Selection of Operation Wrong--try again")
else:
    print("Don't Enter Alnums, strs and symbols for int choice--try again")