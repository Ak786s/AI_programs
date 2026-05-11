graph = {
    '0': ['1', '2'],
    '1': ['0', '3', '4'],
    '2': ['0'],
    '3': ['1'],
    '4': ['1', '2']
}


# ---------------- BFS ----------------

visited = []
queue = []


def bfs(visited, graph, node):
    visited.append(node)
    queue.append(node)

    while queue:
        m = queue.pop(0)

        print(m, end=" ")

        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)


print("Following is the Breadth-First Search")

bfs(visited, graph, '0')


# ---------------- DFS ----------------

def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)

    print(start, end=" ")

    for next_node in graph[start]:
        if next_node not in visited:
            dfs(graph, next_node, visited)

    return visited


print("\n\nFollowing is the Depth-First Search")

dfs(graph, '0')