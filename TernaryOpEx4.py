#Program to check if character is VOWELS
x = input("Enter a character: ")
res = "Vowel" if x in ("AEIOUaeiou") or ["A", "E", "I", "O", "U", "a", "e", "i", "o", "u"] else "Not Vowels"
print("{} is {}".format(x,res))