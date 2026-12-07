#DANIEL IVAN CASTILLO
#BAET 2102
#EVEN NUMBERS FILTER

numbers = [3, 16, 21, 28, 35, 40, 47, 52, 9, 24]

even_numbers = [value for value in numbers if value % 2 == 0]

print("Original list:", numbers)
print("Even numbers:", even_numbers)
