ls=list(map(int,input("Enter values:").replace(" ","").split(",")))
n=len(ls)
cs=ms=ls[0]
for num in ls[1:]:
    cs=max(num,num+cs)
    ms=max(ms,cs)
print(ms)