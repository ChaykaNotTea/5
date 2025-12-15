from collections import deque

class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = {}

    def add_edge(self, vertex1, vertex2, weight=1):
        if vertex1 not in self.adj_list:
            self.add_vertex(vertex1)
        if vertex2 not in self.adj_list:
            self.add_vertex(vertex2)
        self.adj_list[vertex1][vertex2] = weight
        self.adj_list[vertex2][vertex1] = weight  # Для неориентированного графа

    def get_vertices(self):
        return list(self.adj_list.keys())

    def get_neighbors(self, vertex):
        if vertex in self.adj_list:
            return list(self.adj_list[vertex].keys())
        return []

def bfs(graph, start_vertex):
    if start_vertex not in graph.adj_list:
        return []
    visited = []
    queue = deque([start_vertex])
    visited_set = {start_vertex}
    while queue:
        vertex = queue.popleft()
        visited.append(vertex)
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited_set:
                visited_set.add(neighbor)
                queue.append(neighbor)
    return visited

def dfs(graph, start_vertex):
    if start_vertex not in graph.adj_list:
        return []
    visited = []
    stack = [start_vertex]
    visited_set = {start_vertex}
    while stack:
        vertex = stack.pop()
        visited.append(vertex)
        for neighbor in reversed(graph.get_neighbors(vertex)):
            if neighbor not in visited_set:
                visited_set.add(neighbor)
                stack.append(neighbor)
    return visited
if __name__ == "__main__":
    g = Graph()
    edges = [
        ('A', 'B'),
        ('A', 'C'),
        ('B', 'D'),
        ('C', 'E'),
        ('D', 'E')
    ]

    for v1, v2 in edges:
        g.add_edge(v1, v2)

    print("Вершины графа:", g.get_vertices())
    print("Соседи A:", g.get_neighbors('A'))
    print("Соседи B:", g.get_neighbors('B'))

    print("\nBFS обход :", bfs(g, 'A'))
    print("DFS обход :", dfs(g, 'A'))

    g2 = Graph()
    g2.add_edge('X', 'Y', 5)
    g2.add_edge('X', 'Z', 3)
    g2.add_edge('Y', 'Z', 2)

    print("\nВзвешенный граф:")
    print("Рёбра из X:", g2.adj_list['X'])
    print("BFS:", bfs(g2, 'X'))
    print("DFS:", dfs(g2, 'X'))