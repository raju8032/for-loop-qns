#print all the factor of a number 
n = int(input("please tell the number you want the factorial of"))
for i in range(1,n+1):
    if n%i==0:
        print(i)
