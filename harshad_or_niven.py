def check_hr_nv(num):
    n=len(str(num))
    return num%n==0 
num=int(input("Enter a number:"))
res=check_hr_nv(num)
print(res)