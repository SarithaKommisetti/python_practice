ls=list(map(int,input().split()))
ls.sort()
s=sum(ls)
n=ls[-1]
lc=[i for i in range(1,n+1)]
slc=sum(lc)
print(slc-s)