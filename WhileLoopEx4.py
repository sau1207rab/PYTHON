#Program for computing sum of N Natural Numbers and Squares sum and cubes sum also
n = int(input("Enter How Many Numbers you want to generate: "))
if(n<=0):
    print("{} is Invalid Input".format(n))
else:
    print("="*70)
    print("\tSum\t\t\tSquare of sum\t\tCubes of sums")
    print("="*70)
    i = 1
    s = 0
    ss = 0
    cs = 0
    while(i<=n):
        print("\t{}\t\t\t{}\t\t\t{}".format(i,i**2,i**3))
        s = s + i
        ss = ss + i**2
        cs = cs + i**3
        i = i + 1
    else:
        print("="*70)
        print("\t{}\t\t\t{}\t\t\t{}".format(s,ss,cs))
        print("="*70)