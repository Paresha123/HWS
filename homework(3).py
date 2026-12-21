import random

lst = []
lst2 = []

for i in range(20):
    lst.append(random.randint(-50, 50))

for i in lst:
    if i % 2 == 0:
        lst2.append(i)
print(lst)
print(lst2)