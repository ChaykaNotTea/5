import heapq

def dijkstra(graph, start_vertex):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start_vertex] = 0
    priority_queue = [(0, start_vertex)]
    visited = set()
    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        if current_distance > distances[current_vertex]:
            continue
        visited.add(current_vertex)
        for neighbor, weight in graph[current_vertex].items():
            if neighbor in visited:
                continue
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

def dijkstra_optimized(graph, start_vertex):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start_vertex] = 0

    priority_queue = [(0, start_vertex)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


# Пример использования
if __name__ == "__main__":
    # Пример графа из 5 вершин
    graph_example = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2},
        'E': {'C': 10, 'D': 2}
    }

    print("Граф:")
    for vertex in graph_example:
        print(f"  {vertex}: {graph_example[vertex]}")

    print("\nКратчайшие расстояния от A:")
    distances = dijkstra(graph_example, 'A')
    for vertex in sorted(distances):
        print(f"  {vertex}: {distances[vertex]}")

    print("\nТест на разных начальных вершинах:")
    test_cases = ['A', 'B', 'E']
    for start in test_cases:
        distances = dijkstra(graph_example, start)
        print(f"\nОт {start}:")
        for vertex in sorted(distances):
            print(f"  {vertex}: {distances[vertex] if distances[vertex] != float('inf') else '∞'}")

    print("\nПример с недостижимыми вершинами:")
    disconnected_graph = {
        'X': {'Y': 3},
        'Y': {'X': 3},
        'Z': {}
    }

    distances = dijkstra(disconnected_graph, 'X')
    print(f"От X: {distances}")  # Z будет float('inf')