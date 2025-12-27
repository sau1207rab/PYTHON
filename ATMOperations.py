#ATM Operations
from ATMExceptions import DepositError, WithdrawError,InsuffFundError
balance = 1000 #Here balance is global Variable
def deposit():
    depositAmt = float(input("Enter Your Deposit Amount: ")) #May raise ValueError
    if(depositAmt <= 0):
        raise DepositError
    else:
        global balance
        balance = balance + depositAmt
        print("\tYour account credited with INR {}".format(depositAmt))
        print("\tNow Available balance in your account xxxxx125 : INR {}".format(balance))
def withdraw():
    global balance
    wamt = float(input("Enter an amount to withdraw: "))
    if(wamt <= 0):
        raise WithdrawError
    elif(wamt>balance):
        raise InsuffFundError
    else:
        balance = balance - wamt
        print("\tYour account debited with INR {}".format(wamt))
        print("\tNow, Available balance in your account xxxxxxxx234 : INR {}".format(balance))
def BalanceEnquiry():
    print("\tAvailable balance in your account xxxxxxx234: INR {}".format(balance))