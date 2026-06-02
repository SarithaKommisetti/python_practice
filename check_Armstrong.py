def check_Armstrong(num):
    temp=num 
    n=len(str(num))
    s=0
    while temp!=0:
        digit=temp%10 
        s+=(digit**n) 
        temp//=10 
    return s==num

    pass 
num=int(input("Enter a number:"))
res=check_Armstrong(num)
print(res)