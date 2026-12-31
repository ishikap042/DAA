# # import sys

# # def min_dist(dist, visited):
# #     minimum = sys.maxsize
# #     ind = -1

# #     for k in range(6):
# #         if not visited[k] and dist[k] <= minimum:
# #             minimum = dist[k]
# #             ind = k

# #     return ind


# # def greedy_dijkstra(graph, src):
# #     dist = [sys.maxsize] * 6
# #     visited = [False] * 6

# #     dist[src] = 0

# #     for _ in range(6):
# #         m = min_dist(dist, visited)
# #         visited[m] = True

# #         for k in range(6):
# #             if not visited[k] and graph[m][k] and dist[m] != sys.maxsize and dist[m] + graph[m][k] < dist[k]:
# #                 dist[k] = dist[m] + graph[m][k]

# #     print("Vertex\t\tdist from source vertex")

# #     for k in range(6):
# #         str_val = chr(65 + k)
# #         print(str_val, "\t\t\t", dist[k])


# # graph = [
# #     [0, 1, 2, 0, 0, 0],
# #     [1, 0, 0, 5, 1, 0],
# #     [2, 0, 0, 2, 3, 0],
# #     [0, 5, 2, 0, 2, 2],
# #     [0, 1, 3, 2, 0, 1],
# #     [0, 0, 0, 2, 1, 0]
# # ]

# # greedy_dijkstra(graph, 0)



# def dijkstra(graph, src):
#     n = len(graph)
#     dist = [float('inf')] * n
#     visited = [False] * n
#     dist[src] = 0

#     for _ in range(n):
#         m = -1
#         for i in range(n):
#             if not visited[i] and (m == -1 or dist[i] < dist[m]): #find min dis
#                 m = i

#         if dist[m] == float('inf'):
#             break#if dif is infinity then stop the loop

#         visited[m] = True

#         for i in range(n):
#             if graph[m][i] and not visited[i]:
#                 dist[i] = min(dist[i], dist[m] + graph[m][i])
#                                 #avilabledis , navu dis 
#     for i in range(n):
#         print(chr(65+i), dist[i])


# graph = [
#     [0, 1, 2, 0, 0, 0],
#     [1, 0, 0, 5, 1, 0],
#     [2, 0, 0, 2, 3, 0],
#     [0, 5, 2, 0, 2, 2],
#     [0, 1, 3, 2, 0, 1],
#     [0, 0, 0, 2, 1, 0]
# ]

# dijkstra(graph, 0)



def dijkstra(graph, src):
    n = len(graph)
    dist = [float('inf')] * n
    visited = [False] * n
    dist[src] = 0

    for _ in range(n):
        m = -1

        for i in range(n):
            if not visited[i] and (m == -1 or dist[i] < dist[m]):
                m = i

        if m == -1 or dist[m] == float('inf'):
            break

        visited[m] = True

        for i in range(n):
            if graph[m][i] and not visited[i]:
                dist[i] = min(dist[i], dist[m] + graph[m][i])

    for i in range(n):
        print(chr(65+i), dist[i])


graph = [
    [0, 1, 2, 0, 0, 0],
    [1, 0, 0, 5, 1, 0],
    [2, 0, 0, 2, 3, 0],
    [0, 5, 2, 0, 2, 2],
    [0, 1, 3, 2, 0, 1],
    [0, 0, 0, 2, 1, 0]
]

dijkstra(graph, 0)
