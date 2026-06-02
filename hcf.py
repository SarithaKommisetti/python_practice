'''
def check_hcf(a,b):
    while b:
        a,b=b,a%b 
    return a
    pass 
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
res=check_hcf(a,b)
print(res)
'''
import math 
a=int(input("Enter value of a:"))
b=int(input("Enter value of b:"))
res=math.gcd(a,b)
print(res)