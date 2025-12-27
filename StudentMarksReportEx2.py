#Validation of student number
while(True):
    sno = int(input("Enter Student Number(100-200): "))
    if sno in range(100, 201):
        break
    else:
        print("\t{} is Invalid Student Number--Try again".format(sno))

#Validation of student Name
while(True):
    name = input("Enter the name: ")
    words = name.split()
    nv = True
    for word in words:
        if(not word.isalpha()):
            nv = False
            break
    if(nv):
        break
    else:
        print("\t {} is Invalid Name:".format(name))
#Validation of C Lang Marks-- 0 to 100
while(True):
    cm = input("Enter the C Langauge marks (0-100): ")
    if(cm.isdigit()) and (0<=int(cm)<=100):
        break
    else:
        print("\t{} is Invalid Marks in C--Try Again".format(cm))
#validation of C++ lang Marks -- 0 to 100
while(True):
    cppm = input("Enter the C++ Language Marks (0-100): ")
    if(cppm.isdigit()) and (0<=int(cppm)<=100):
        break
    else:
        print("\t{} is Invalid marks in C++ -- try again".format(cppm))
#validation of Python Marks -- 0 to 100
while(True):
    python = input("Enter the Python marks (0-100): ")
    if(python.isdigit()) and (0<=int(python)<=100):
        break
    else:
        print("\t{} is Invalid marks in Python -- try again")

#Total Marks and Percentage
TotalMarks = int(cm) + int(cppm) + int(python)
percent = (TotalMarks/300)*100
#Grade Calculation
if(int(cm)<40) or (int(cppm)<40) or (int(python)<40):
    grade = "Fail"
else:
    if(percent in range(75,101)):
        grade = "DISTINCTION"
    elif(percent in range(60,75)):
        grade = "FIRST"
    elif(50<=percent<=59):
        grade = "SECOND"
    elif(40<=percent<=49):
        grade = "THIRD"
    else:
        grade = "Fail"
#Displaying The Student Marks Reports
print("*"*70)
print("\t\tSTUDENT MARKS REPORT")
print("*"*70)
print("\t\tStudent numbers: {}".format(sno))
print("\t\tStudent Name: {}".format(name))
print("\t\tStudent Marks in C Language: {}".format(cm))
print("\t\tStudent Makrs in C++ Language: {}".format(cppm))
print("\t\tStudent Marks in Python: {}".format(python))
print("\t\tStudent Total Marks: {}".format(TotalMarks))
print("\t\tStudent Percentage: {}".format(percent))
print("\t\tStudent Grade: {}".format(grade))
print("*"*70)