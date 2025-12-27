#Weekend Calculation
wkd = input("Enter Week Name: ")
if wkd.upper() in ["MONDAY","TUESDAY","WEDNESDAY","THURSDAY","FRIDAY","SATURDAY","SUNDAY","MON","TUE","WED","THU","FRI","SAT","SUN"]:
    match(wkd[0:3].upper()):
        case "MONDAY" | "TUESDAY" | "WEDNESDAY" | "THURSDAY" | "FRIDAY":
            print('{} is Working Day'.format(wkd))
        case "SATURDAY":
            print("{} is Week End".format(wkd))
        case "SUNDAY":
            print('{} is HOLIDAY'.format(wkd))
else:
    print("{} is not a week day".format(wkd))