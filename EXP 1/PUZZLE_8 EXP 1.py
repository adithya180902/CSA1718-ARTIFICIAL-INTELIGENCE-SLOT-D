from collections import deque

# Goal state
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# Generate possible moves
def get_moves(state):

    moves = []
    zero = state.index(0)

    directions = [-3, 3, -1, 1]

    for move in directions:

        new_pos = zero + move

        if new_pos < 0 or new_pos > 8:
            continue

        if move == -1 and zero % 3 == 0:
            continue

        if move == 1 and zero % 3 == 2:
            continue

        new_state = list(state)

        new_state[zero], new_state[new_pos] = (
            new_state[new_pos], new_state[zero])

        moves.append(tuple(new_state))

    return moves


# BFS algorithm
def bfs(start):

    queue = deque([(start, [start])])
    visited = {start}

    while queue:

        state, path = queue.popleft()

        if state == goal:
            return path

        for next_state in get_moves(state):

            if next_state not in visited:

                visited.add(next_state)
                queue.append((next_state, path + [next_state]))

    return None


# Display puzzle
def display(state):

    for i in range(0, 9, 3):
        print(state[i:i + 3])


# Main program
print("     8 PUZZLE PROBLEM USING BFS")

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

print("\nInitial State:")
display(start)

solution = bfs(start)

if solution:

    print("\nSolution Found!")
    print("Shortest Number of Moves:", len(solution) - 1)

    for step, state in enumerate(solution):

        print("\nStep", step)
        display(state)

    print("\nGoal State Reached Successfully!")

else:

    print("\nNo Solution Found!")
