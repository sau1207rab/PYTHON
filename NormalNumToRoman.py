#Program to convert Normal number to Roman number
nn = int(input("Enter a Number to convert into Equivalent Roman Number: "))

if nn <= 0:
    print(f"{nn} is invalid input.")
else:
    while nn >= 1000:
        print("M", end="")
        nn -= 1000
    if nn >= 900:
        print("CM", end="")
        nn -= 900
    elif nn >= 500:
        print("D", end="")
        nn -= 500
    elif nn >= 400:
        print("CD", end="")
        nn -= 400
    while nn >= 100:
        print("C", end="")
        nn -= 100
    if nn >= 90:
        print("XC", end="")
        nn -= 90
    elif nn >= 50:
        print("L", end="")
        nn -= 50
    elif nn >= 40:
        print("XL", end="")
        nn -= 40
    while nn >= 10:
        print("X", end="")
        nn -= 10
    if nn >= 9:
        print("IX", end="")
        nn -= 9
    elif nn >= 5:
        print("V", end="")
        nn -= 5
    elif nn >= 4:
        print("IV", end="")
        nn -= 4
    while nn >= 1:
        print("I", end="")
        nn -= 1
    print()  # Newline after output