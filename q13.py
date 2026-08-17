#count all leters digits and special symbols from a given string
str=input("type the string")

char=0
dig=0
sp=0

for i in str:
    if i.isalpha():
        char+=1
    elif i.isdigit():
        dig+=1
    else:
        sp+=1
print(f"your character count is {char}\nyour digit count is {dig}\nyour special character count is {sp}")