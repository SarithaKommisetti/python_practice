def compress_str(s):
    n=len(s)
    res=""
    for i in range(0,n,2):
        char=s[i]
        count=int(s[i+1])
        res+=(char*count) 
    return res

    pass 
s=str(input("Enter the string:"))
res=compress_str(s)
print(res)