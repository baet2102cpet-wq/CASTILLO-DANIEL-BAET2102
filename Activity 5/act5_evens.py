#DANIEL IVAN CASTILLO
#BAET 2102
#EVEN NUMBERS FILTER

numbers = [12, 7, 9, 4, 15, 22, 31, 18, 6, 11]

even_numbers = [value for value in numbers if value % 2 == 0]

print("Original list:", numbers)
print("Even numbers:", even_numbers)
