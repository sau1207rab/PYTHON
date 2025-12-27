from ATMMenu import menu
from ATMOperations import deposit, withdraw, BalanceEnquiry
from ATMExceptions import DepositError, WithdrawError, InsuffFundError
while(True):
    menu()
    try:
        ch = int(input("Enter Your Choice: "))
        match(ch):
            case 1:
                try:
                    deposit()
                except ValueError:
                    print("\tDon't enter alnums, strs and symbols -- try again")
                except DepositError:
                    print("\tDon't try to deposit -ve or zero value - try again")
            case 2:
                try:
                    withdraw()
                except ValueError:
                    print("Don't enter alnums,strs and symbols -- try again")
                except DepositError:
                    print("\tDon't enter -Ve or Zero value -- try again")
                except InsuffFundError:
                    print("\tYou don't have sufficient funds -- try again with different amount")
            case 3:
                BalanceEnquiry()
            case 4:
                print("Thanks for Using This ATM")
                break
            case _:
                print("Your Selection of operation is wrong -- try again")
    except ValueError:
        print("Your choice must be integer -- Don't enter alnums, strs and symbols -- Try Again")