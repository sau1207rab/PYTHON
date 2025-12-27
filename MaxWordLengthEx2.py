#Program for finding Max Word Length in a Line of Text
line = input("Enter the line of text: ")
dw = {}
words = line.split()
for word in words:
    dw[word] = len(word)
val = dw.values()
print('----------------------------')
print("Largest Word Length")
print('----------------------------')
for word,wordlen in dw.items():
    if(wordlen==max(val)):
        print("'{}'".format(word))
print('----------------------------')