def check_panagram(s):
    alpha="abcdefghijklmnopqrstuvwxyz"
    c=0
    for i in alpha:
        if i in s:
            c+=1 
    return c==26

    pass 
s=str(input())
res=check_panagram(s)
print(res)