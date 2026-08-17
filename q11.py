#reverse a string without using a inbuilt function
string = (input("type anything you want in a reverse way "))
length=len(string)

for i in range (length-1,-1,-1):
    print(string[i],end="")
