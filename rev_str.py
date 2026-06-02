def rev(s):
    n=len(s)
    rs=""
    for i in range(1,n+1):
        rs+=s[-i] 
    return rs

    pass 
s=str(input("Enter the string:"))
res=rev(s)
print(res)