'''
import math 
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
res=math.lcm(a,b)
print(res)
''' 
def check_lcm(a,b):
    greater=max(a,b)
    smaller=min(a,b)
    for i in range(greater,a*b+1,greater):
        if i%smaller==0:
            return i
    pass 
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
res=check_lcm(a,b)
print(res)