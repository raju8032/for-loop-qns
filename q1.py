#seprate each digit of a number and print it on the new line
digit =int( input("enter the digit"))
while digit > 0:
    print(digit % 10)
    digit = digit//10