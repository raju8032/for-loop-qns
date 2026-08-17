n=int(input("tell the number"))
sum=0
for i in range (1,n+1):
    if n%i==0:
        sum = sum+i

if sum==n+1:
    print(f"{n} is a prime number")
else:
    print(f"{n} is not a prime number")


    


