from LogInValidation import validation
from LogInException import LogInUserError, LogInPasswordError

while True:
    try:
        user = input("Enter User Name: ")
        password = input("Enter Your Password: ")
        validation(user, password)  # Assumes this raises exceptions on error
    except LogInUserError:
        print(f"'{user}' is an Invalid User Name.") # type: ignore
    except LogInPasswordError:
        print(f"'{password}' is an Invalid Password.") # pyright: ignore[reportPossiblyUnboundVariable]
    else:
        ch = input("\nDo you want to login with another account? (Yes/No): ")
        if ch.lower() == "no":
            print("Thanks for using this program!")
            break
