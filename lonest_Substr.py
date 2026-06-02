s=str(input("Enter string:"))
cs=set()
lf=0
ml=0
for rt in range(len(s)):
    while s[rt] in cs:
        cs.remove(s[rt])
        lf+=1
    cs.add(s[rt])
    ml=max(ml,rt-lf+1)
print(ml)