#File name and module name
from NameExceptions import InvalidNameError, ZeroLengthNameError,SpaceError
def validate(name:str):
    if(len(name)==0):
        raise ZeroLengthNameError
    elif(name.isspace()):
        raise SpaceError
    else:
        words = name.split()
        res = True
        for word in words:
            if(not word.isalpha()):
                res = False
                break
        if(res):
            return name
        else:
            raise InvalidNameError