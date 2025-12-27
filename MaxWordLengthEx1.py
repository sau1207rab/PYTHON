#Program for finding Max Word Length in a Line of Text
line = input("Enter the line of Text: ")
if(len(line)==0):
    print("Enter the valid input")
else:
    if(line.isspace()):
        print("Don't enter the space")
    else:
        dw = {}
        words = line.split()
        for word in words:
            dw[word]=len(word)
        else:
            val = dw.values()
            print('----------------------------')
            print("Largest Word Length")
            print('----------------------------')
            for word,wordlen in dw.items():
                if(wordlen==max(val)):
                    print("'{}'".format(word))
            print('----------------------------')