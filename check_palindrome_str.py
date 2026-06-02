def check_palindrome(s):
    n=len(s)
    rs=""
    for i in range(1,n+1):
        rs+=s[-i]
    return s==rs
    #return s==s[::-1]
    pass 

s=str(input("Enter the string:"))
res=check_palindrome(s)
print(res)