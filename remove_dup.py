def remove_dup(ls):
    s=list(set(ls))
    s.sort()
    return s
    pass 
ls=list(map(int,input("Enter the value:").split()))
res=remove_dup(ls)
print(res)