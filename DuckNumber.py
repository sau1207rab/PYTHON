#Deciding whether number is duck or not
num = (input("Enter a Number for Deciding whether It is Duck OR Not: "))
# if(num[0] =='0'):
#     print("{} is not a duck number".format(num))
# else:
    # res = "Not Duck"
    # for d in num:
    #     if(d=="0"):
    #         res="Duck"
    #         break
    # print("{} is {}".format(res,num))
for d in num:
    if num[d]==0:
        print("It is not a duck number")