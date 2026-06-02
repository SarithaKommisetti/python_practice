'''
num=input("Enter value:")
try:
    dn=int(num,2)
    print(dn) 
except ValueError:
    print("Invalid input..")
''' 

num=input("Enter value:")
dn=0
for digit in num:
    dn=(dn*2)+int(digit)
print(dn)

