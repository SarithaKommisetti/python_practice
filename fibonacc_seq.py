def fib(num):
    '''
    a,b=0,1 
    for i in range(num):
        a,b=b,a+b 
    return a
    ''' 
    #recursion 
    if num<=0:
        return 0
    elif num==1:
        return 1
    elif num>1:

        return fib(num-1)+fib(num-2)
    pass 
num=int(input("Enter the value:"))
res=fib(num)
print(res)
for i in range(num):
    print(fib(i))