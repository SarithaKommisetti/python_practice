ls=list(map(int,input("Enter values:").split()))
target=int(input("Enter the value:"))
n=len(ls)
l=0 
h=n-1
found=False
while l<=h:
    m=(l+h)//2 
    if ls[m]==target:
        print("Element found at:",m)
        found=True
        break
    elif ls[m]<target:
        l=m+1 
    else:
        h=m-1
if not found:
    print("Element not found")
        

