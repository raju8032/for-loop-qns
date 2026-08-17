#print the sum of all the even and odd numbers in a range serately
n=int(input("tell the number you want"))
sum_even=0
sum_odd=0
for i in range (0,n+1):
    if i%2==0:
        sum_even=sum_even+i
    else:
        sum_odd=sum_odd+i
print(f"the sum of the even numbers is {sum_even}")
print(f"the sum of the odd numbers is{sum_odd}")