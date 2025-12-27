#LoginValidation.py<--File Name and Module Name
from LogInException import LogInUserError, LogInPasswordError
def welcome(uname):
    print("Hi {}, Good Morning-Good Remberence about user name and Pwd".format(uname))
def validation(uname,pwd):
    usernames=["Python","Java","C"]
    passwords=["Rossum","James","Ritche"]
    if uname not in usernames:
        raise LogInUserError
    else:
        if pwd not in passwords:
            raise LogInPasswordError
        else:
            welcome(uname) # Function Call
