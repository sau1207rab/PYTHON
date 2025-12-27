s = "PYTHON"
for ch in s:
    if(ch=="T"):
        continue
    print(ch,end="")
print()
i = 0
while(i<len(s)):
    if(s[i]=="T"):
        i = i+1
        continue
    print(s[i], end="")
    i=i+1