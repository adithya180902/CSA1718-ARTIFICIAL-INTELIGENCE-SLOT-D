from collections import deque

def valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False

    mr = 3 - m
    cr = 3 - c

    if m > 0 and m < c:
        return False

    if mr > 0 and mr < cr:
        return False

    return True


def missionaries_cannibals():
    start = (3, 3, 0)
    goal = (0, 0, 1)

    moves = [(2, 0), (0, 2), (1, 0),
             (0, 1), (1, 1)]

    queue = deque([(start, [start])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state in visited:
            continue

        visited.add(state)

        if state == goal:
            print("Solution Path:")
            for s in path:
                print(s)
            return

        m, c, boat = state

        for dm, dc in moves:
            if boat == 0:
                new_state = (m - dm, c - dc, 1)
            else:
                new_state = (m + dm, c + dc, 0)

            if valid(new_state[0], new_state[1]):
                if new_state not in visited:
                    queue.append((new_state,
                                  path + [new_state]))

    print("No Solution")


missionaries_cannibals()
