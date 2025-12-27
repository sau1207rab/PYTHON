#Validation of student number
while(True):
    sno = int(input("Enter Student Number(100-200): "))
    if(sno >=100 and sno <=200):
      print("number is correct")        
    else:
        print("\t{} is Invalid Student Number--Try again".format(sno))
        
# while(True):
#     name = input("Enter the name: ")
#     words = name.split()
#     nv = True
#     for word in words:
#         if(not word.isalpha()):
#             nv = False
#             break
#     if(nv):
#         break
#     else:
#         print("{} is not valid name".format(name))
    