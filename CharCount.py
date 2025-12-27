word = input("Enter the word: ")
for char in set(word):
    print("{} {}".format(char, word.count(char)))

# dw = {}
# for char in word:
#     if char in dw:
#         dw[char] += 1
#     else:
#         dw[char] = 1
# print(dw)