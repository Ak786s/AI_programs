import heapq

# Heuristic Function
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# A* Algorithm
def astar(maze, start, goal):

    pq = []
    heapq.heappush(pq, (0, start))

    visited = set()

    parent = {}

    cost = {start: 0}

    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    while pq:

        current_f, current = heapq.heappop(pq)

        print("Exploring:", current)

        if current == goal:
            print("\nGoal Reached!")
            break

        visited.add(current)

        for d in directions:

            neighbor = (
                current[0] + d[0],
                current[1] + d[1]
            )

            # Boundary Check
            if not (
                0 <= neighbor[0] < len(maze)
                and 0 <= neighbor[1] < len(maze[0])
            ):
                continue

            # Wall or Visited Check
            if maze[neighbor[0]][neighbor[1]] == 1 or neighbor in visited:
                continue

            new_cost = cost[current] + 1

            if neighbor not in cost or new_cost < cost[neighbor]:

                cost[neighbor] = new_cost

                f = new_cost + heuristic(neighbor, goal)

                heapq.heappush(pq, (f, neighbor))

                parent[neighbor] = current

                print("Adding:", neighbor, "f =", f)

    # If goal not reached
    if goal not in parent and goal != start:
        return "No Path Found"

    # Reconstruct Path
    path = []

    node = goal

    while node != start:
        path.append(node)
        node = parent[node]

    path.append(start)

    path.reverse()

    return path


# Maze
maze = [
    [0,0,0,1,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
]

start = (0,0)
goal = (4,4)

# Run A*
path = astar(maze, start, goal)

print("\nShortest Path:")
print(path)
