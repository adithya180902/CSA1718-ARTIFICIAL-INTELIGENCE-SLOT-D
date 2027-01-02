from collections import deque

def water_jug(jug1, jug2, target):
    queue = deque([((0, 0), [])])
    visited = set()

    while queue:
        (a, b), path = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        path = path + [(a, b)]

        if a == target or b == target:
            print("Solution Path:")
            for state in path:
                print(state)
            return

        states = [
            (jug1, b),
            (a, jug2),
            (0, b),
            (a, 0),
            (a - min(a, jug2 - b), b + min(a, jug2 - b)),
            (a + min(b, jug1 - a), b - min(b, jug1 - a))
        ]

        for state in states:
            if state not in visited:
                queue.append((state, path))

    print("No Solution")


jug1 = int(input("Enter Jug 1 capacity: "))
jug2 = int(input("Enter Jug 2 capacity: "))
target = int(input("Enter target amount: "))

water_jug(jug1, jug2, target)
