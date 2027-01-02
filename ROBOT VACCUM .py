rooms = {
    'A': 'Dirty',
    'B': 'Dirty',
    'C': 'Clean',
    'D': 'Dirty'
}

position = 'A'

print("Initial Room Status:")
print(rooms)

for room in rooms:
    position = room

    print("\nVacuum is in Room:", position)

    if rooms[position] == 'Dirty':
        print("Room is Dirty. Cleaning...")
        rooms[position] = 'Clean'
    else:
        print("Room is already Clean.")

print("\nFinal Room Status:")
print(rooms)

print("\nAll rooms are cleaned successfully!")
