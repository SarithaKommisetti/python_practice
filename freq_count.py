from collections import Counter
def freq_count(ls):
    c=Counter(ls)
    return dict(c)
    pass 
ls=list(map(int,input().split()))
res=freq_count(ls)
print(res)