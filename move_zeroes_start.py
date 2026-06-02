def move_zeroes_begin(ls):
    n=len(ls)
    j=n-1
    for i in range(n-1,-1,-1):
        if ls[i]!=0:
            ls[i],ls[j]=ls[j],ls[i]
            j-=1
    return ls
    pass

ls=list(map(int,input("Enter the values:").split()))
res=move_zeroes_begin(ls)
print(res)