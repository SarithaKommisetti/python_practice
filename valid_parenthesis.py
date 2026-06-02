def valid_parenthesis(s):
    if len(s)%2!=0:
        return False
    stack=[]
    bracket_map={')':'(','}':'{',']':'['}
    for char in s:
        if char in bracket_map:
            top_element=stack.pop() if stack else "#"
            if bracket_map[char]!=top_element:
                return False
        else:
            stack.append(char) 
    return not stack

s=str(input("Enter the string:"))
res=valid_parenthesis(s)
print(res)