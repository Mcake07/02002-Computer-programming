import numpy as np
n = 20

numbers1 = []

for i in range(n):
    numbers1.append(2 ** i)

print(numbers1)


amount = 20
n = np.arange(amount)
numbers = 2 ** n
print(numbers)
print(numbers1 == numbers)