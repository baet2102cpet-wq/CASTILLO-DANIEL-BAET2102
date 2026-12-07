#DANIEL IVAN CASTILLO
#BAET 2102
#SKIP THE THREES

total = 0
values = range(1, 51)

for value in values:
    if value % 3 != 0:
        print(value, end=" ")
        total += value

print("\nSum:", total)
