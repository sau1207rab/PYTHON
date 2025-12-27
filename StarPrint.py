# for i in range(1,6):
#     print("*"*i)
# for i in range(6,1,-1):
#     print("*"*i)
#Square Star Print
# for i in range(1,6):
#     for j in range(1,6):
#         if(i==1) or (i==5) or (j==1) or (j==5):
#             print("*", end=" ")
#         else:
#             print(" ",end=" ")
#     print()

#Print 1 to 5 in row

for i in range(1,6):
    ch = ord('A')
    for j in range(1,i):
        print(chr(ch), end=" ")
        ch += 1
    print()