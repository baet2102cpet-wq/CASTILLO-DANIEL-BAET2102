#DANIEL IVAN CASTILLO
#BAET 2102
#NAME REVERSER

entered_names = []

index = 1
while index <= 5:
    person = input(f"Enter name {index}: ")
    entered_names.append(person)
    index += 1

backwards_names = list(reversed(entered_names))
alphabetical_names = sorted(entered_names)

print("Names in reverse order:", backwards_names)
print("Names in alphabetical order:", alphabetical_names)
print("Original list (unchanged):", entered_names)
