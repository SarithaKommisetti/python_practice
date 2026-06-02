def second_largest(ls):
    largest=float('-inf')
    second_largest=float('-inf')
    for num in ls:
        if num>largest:
            second_largest=largest 
            largest=num 
        elif num>second_largest and num!=largest:
            second_largest=num
    return second_largest
    pass 
ls=list(map(int,input("Enter values:").split()))
res=second_largest(ls)
print(res)