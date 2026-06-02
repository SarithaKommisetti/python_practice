def two_sum(ls,t):
    d={}
    for i,v in enumerate(ls):
        df=t-v 
        if df in d:
            return [d[df],i]
        d[v]=i
    return []
    pass 
ls=list(map(int,input("Enter values:").split()))
t=int(input("Enter value:"))
res=two_sum(ls,t)
print(res)