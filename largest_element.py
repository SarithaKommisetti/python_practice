def largest_element(ls):
    mx=float('-inf')
    for num in ls:
        if num>mx:
            mx=num 
    return mx
    pass 
ls=list(map(int,input("Enter elements:").split()))
res=largest_element(ls)
print(res)