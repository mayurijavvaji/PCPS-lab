#sum of digits
n=int(input("enter any number:"))
total=0
while n>0:
    digit=n%10
    total=total+digit
    n=n//10
print("sum of digits:" ,total)