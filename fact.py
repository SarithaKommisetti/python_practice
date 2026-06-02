def fact(num):
    
    if num==0:
        return 1 
    else:
        return num*fact(num-1)
    
    pass 
num=int(input("Enter the value:"))
res=fact(num)
print(res)