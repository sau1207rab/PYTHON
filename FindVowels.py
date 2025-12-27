#write a program to find all vowels in A - Z
for ch in range(97,122):
    if chr(ch) not in list("aeiou"):
        print("{} is Vowel".format(chr(ch)))
    