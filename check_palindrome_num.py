def check_palindrome(num):
    temp=num
    rev=0 
    while temp!=0:
        digit=temp%10 
        rev=(rev*10)+digit 
        temp//=10 
    return rev==num



    pass 
num=int(input())
res=check_palindrome(num)
print(res)