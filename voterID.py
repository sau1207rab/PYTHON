#Program for Deciding weather the citizen is Eligible Vote Or Not
age = int(input("Enter Your Age: "))
if(age<18):
    print("\t{} Years Citizen are not valid to vote".format(age))
else:
    print("\tCongrats {} Years Citizen are valid to vote".format(age))