s=input("Enter string:")
n=len(s)
res=""
for i in range(n):
    for j in range(i+1,n):
        temp=s[i:j+1]
        if temp==temp[::-1] and len(temp)>len(res):
            res=temp 
print(res)
