#recursion
def power(base, exp):
    if exp == 0:
        return 1
    else:
        return base * power(base, exp - 1)

print("Power using recursion:", power(2, 3))

#iterative
base = 2
exp = 3
result = 1

for i in range(exp):
    result = result * base

print("Power using iteration:", result)