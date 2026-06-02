s=input("Enter string:")
words=s.strip().split()
if words:
    print(len(words[-1]))
else:
    print("0")