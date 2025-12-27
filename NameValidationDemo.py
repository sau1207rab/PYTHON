#Main Program
from NameExceptions import InvalidNameError, ZeroLengthNameError, SpaceError
from NameValidations import validate
while True:
    try:
        name = input("Enter Your Name: ")
        res = validate(name)
    except InvalidNameError:
        print("{} is Invalid Name".format(name)) # pyright: ignore[reportPossiblyUnboundVariable]
    except ZeroLengthNameError:
        print("Try to Enter Your Name")
    except SpaceError:
        print("Don't give only space for your name")
    else:
        print("'{}' is Valid Name: ".format(res))
        break