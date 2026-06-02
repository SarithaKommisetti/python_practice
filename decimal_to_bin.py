'''
num=int(input("Enter the number:"))
res=bin(num)[2:]
print(res)
'''

def db(num):
    bn=""
    if num==0:
        bn="0"
    else:
        bn=""
        temp=num 
        while temp!=0:
            rem=temp%2 
            bn=str(rem)+bn 
            temp//=2 
    return bn
    pass 
num=int(input("Enter the number:"))
res=db(num) 
print(res)
