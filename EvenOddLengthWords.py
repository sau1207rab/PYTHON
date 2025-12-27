def findwordlength(line):
    if(len(line)==0):
        print("Enter Line of Text and It should Have words -- try again")
    elif(line.isspace()):
        print("Line shouldn't be empty -- try again")
    else:
        odddict = {}
        evendict = {}
        words = line.split()
        for word in words:
            if(len(word)%2==0):
                evendict[word]=len(word)
            else:
                odddict[word]=len(word)
        else:
            print("Even words and their Length")
            for w,l in evendict.items():
                print("\t{}---->{}".format(w,l))
            print("------------------------------------")
            print("Odd words and their Length")
            for w,l in odddict.items():
                print("\t{}---->{}".format(w,l))
            print("=============OR=====================")
            print("Even words and their Length")
            for wl in evendict.items():
                print("\t{}---->{}".format(wl[0],wl[1]))
            print("-----------------OR---------------------")
            print("Odd words and their Length")
            for x in odddict.keys():
                print("\t{}---->{}".format(x, odddict.get(x)))
#Main Program
line = input("Enter the line of text: ")
findwordlength(line)