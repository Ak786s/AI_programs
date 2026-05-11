def print_array(arr, min_idx, i):
    result = []

    for idx, num in enumerate(arr):
        if idx == min_idx or idx == i:
            result.append(f"[{num}]")
        else:
            result.append(str(num))

    print(" ".join(result))


def selection_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        min_idx = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]

        print(f"Iteration {i + 1}: ", end="")
        print_array(arr, min_idx, i)


arr = [64, 25, 12, 22, 11]

print("Original array:", arr)

selection_sort(arr)

print("Sorted array:", arr)



import sys
def prim_mst(graph, vertices):
    selected = [False] * vertices
    selected[0] = True

    print("Edge \tWeight")

    for _ in range(vertices - 1):
        minimum = sys.maxsize
        x = 0
        y = 0

        for i in range(vertices):
            if selected[i]:

                for j in range(vertices):
                    if (not selected[j]) and graph[i][j]:

                        if minimum > graph[i][j]:
                            minimum = graph[i][j]
                            x = i
                            y = j

        print(f"{x} - {y}\t{graph[x][y]}")
        selected[y] = True


graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

vertices = len(graph)

prim_mst(graph, vertices)