import heapq

# Maze Representation
maze = [
    ['S', '.', '.', '#', '.'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', 'G']
]

ROWS = len(maze)
COLS = len(maze[0])


# Find Start and Goal
def find_positions():
    start = goal = None

    for r in range(ROWS):
        for c in range(COLS):
            if maze[r][c] == 'S':
                start = (r, c)

            if maze[r][c] == 'G':
                goal = (r, c)

    return start, goal


# Manhattan Distance
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# A* Algorithm
def astar(start, goal):

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}

    g_score = {start: 0}

    while open_set:

        _, current = heapq.heappop(open_set)

        if current == goal:

            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path

        row, col = current

        directions = [
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1)    # Right
        ]

        for dr, dc in directions:

            nr = row + dr
            nc = col + dc

            if (0 <= nr < ROWS and
                0 <= nc < COLS and
                maze[nr][nc] != '#'):

                neighbor = (nr, nc)

                tentative_g = g_score[current] + 1

                if (neighbor not in g_score or
                    tentative_g < g_score[neighbor]):

                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g

                    f_score = (
                        tentative_g +
                        heuristic(neighbor, goal)
                    )

                    heapq.heappush(
                        open_set,
                        (f_score, neighbor)
                    )

    return None


# Visualization
def show_path(path):

    display = [row[:] for row in maze]

    if path:
        for r, c in path:
            if display[r][c] not in ['S', 'G']:
                display[r][c] = '*'

    for row in display:
        print(" ".join(row))


# Run
start, goal = find_positions()

path = astar(start, goal)

if path:
    print("Shortest Path Found!\n")
    show_path(path)
    print("\nPath Length:", len(path)-1)

else:
    print("Goal is unreachable.")