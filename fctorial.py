#Recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = 5
print("Factorial using recursion:", factorial(num))

#iterative
num = 5
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial using iteration:", fact)