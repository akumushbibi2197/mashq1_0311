#1-misol
roy = (1, 2, 3, 4, 5, 6, 7)
print(roy)
summa = sum(roy)
print(f"Tuple yig'indisi {summa} ga teng")

#2-misol
t1 = (1, 2, 3)
print(t1)

t2 = (4, 5, 6)
print(t2)

t3 = t1 + t2
print(t3)

#3-misol
t_roy = (1, 2, 3, 4, 4, 6, 5, 7, 8, 8)
print(t_roy)
for i in t_roy:
    if i % 2 == 0:
        print(i)

# 4-misol
t_roy = (1, 2, 3, 4, 5, 6, 7, 8, 9)
print(t_roy)
print(t_roy[::-1])

#5-misol
t_roy = (1, 2, 3, 4)
print(t_roy)

for i in t_roy:
    print(i ** 2)

