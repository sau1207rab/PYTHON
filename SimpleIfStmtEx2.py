#Program for accepting Numerical Value and find smallest among them anc check for equality
print("Enter two values: ")
a,b = float(input()),float(input())
if(a<b):
    print("min({},{}) = {}".format(a,b,a))
if(b<a):
    print("min({},{})={}".format(a,b,b))
if(a==b):
    print("min({},{})={}".format(a,b,"Both values or equal"))
print("program exution completed")