#Program for validating the Name
name = input("Enter the name: ")
print("Given Name: {}".format(name))
words = name.split()
print("Given Name: {}".format(words))
for word in words:
    if(not word.isalpha()):
        print("Given word is not valid: {}".format(word))    
    else:
        print("Given word is valid: {}".format(word))