def check_prime(num):
    if num==0 or num==1 or num%2==0:
        return False
    elif num==2:
        return True
    elif num>2:
        for i in range(2,num):
            if num%i==0:
                return False
        return True
    
num=int(input("Enter the number:"))
res=check_prime(num) 
print(res)