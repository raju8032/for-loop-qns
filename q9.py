#accept a number and check if it is a perfect number or not
n = int(input("tell the number you want to find if it is a perfect number or not"))
sum = 0
for i in range(1,n):
    if n%i==0:
        sum = sum+i

if sum == n:
    print(f"{n}is a perfect number")
else:
    print(f"{n} is not a perfect number")