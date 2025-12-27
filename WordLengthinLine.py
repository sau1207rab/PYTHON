#Program for Accepting a Line of Text and File all words length
line = input("Enter a Line of Text: ")
if(len(line)==0):
    print("Enter a Line of Text--Try again")
else:
    if(line.isspace()):
        print("Don't Enter Space--Try again")
    else:
        words = line.split()
        print("Given line = {}".format(line))
        for word,wordlen in words:
            print("\t\t{}--->{}".format(word,len(word)))