#Program for reading thr value from KBD and decide whether it is Palindrome or Not
value = input("Enter a Value: ")
res = "Palindrome" if value == value[::-1] else "Not Palindrome"
print("{} is {}".format(value,res))