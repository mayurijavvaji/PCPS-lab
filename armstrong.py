num = int(input("Enter a number: "))
temp = num
total = 0
power = len(str(num))

while num > 0:
    digit = num % 10
    total = total + digit ** power
    num = num // 10

if temp == total:
    print("Armstrong number")
else:
    print("Not an Armstrong number")