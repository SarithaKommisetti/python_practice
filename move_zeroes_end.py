def move_zeroes_end(ls):
    n=len(ls)
    i=0 
    '''
    for num in ls:
        if num!=0:
            ls[i]=num 
            i+=1 
    for j in range(i,n):
        ls[j]=0 
    return ls
    ''' 
    for j in range(n):
        if ls[j]!=0:
            ls[j],ls[i]=ls[i],ls[j]
            i+=1 

    return ls

            
    pass 
ls=list(map(int,input("Enter the value:").split()))
res=move_zeroes_end(ls)
print(res)