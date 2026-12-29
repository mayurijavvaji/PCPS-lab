#recursion
def sum_digits(n):
    if n == 0:
        return 0
    else:
        return (n % 10) + sum_digits(n // 10)

num = 1234

print("Sum using recursion:", sum_digits(num))
#iterative
num = 1234
total = 0

while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10

print("Sum using iteration:", total)