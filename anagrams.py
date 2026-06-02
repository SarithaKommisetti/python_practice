def check_anagram(s,t):
    if len(s)!=len(t):
        return False 
    elif s=="" or t=="" or(s=="" and t==""):
        return False 
    elif sorted(s)==sorted(t):
        return True 
    elif sorted(s)!=sorted(t):
        return False 
    pass 
s=str(input("Enter the string:"))
t=str(input("Enter the string:"))
res=check_anagram(s,t)
print(res)