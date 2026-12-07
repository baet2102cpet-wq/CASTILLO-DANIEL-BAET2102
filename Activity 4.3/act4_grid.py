#DANIEL IVAN CASTILLO
#BAET 2102
#MULTIPLICATION GRID

size = 0

while size < 1 or size > 10:
    try:
        size = int(input("Size: "))
        if size < 1 or size > 10:
            print("Please enter a size from 1 to 10.")
    except ValueError:
        print("Invalid input. Please enter an integer from 1 to 10.")
        size = 0

row = 1
while row <= size:
    line = ""
    column = 1
    while column <= size:
        line += f"{row * column:4d}"
        column += 1
    print(line)
    row += 1
