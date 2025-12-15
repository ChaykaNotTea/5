import heapq

def networkDelayTime(times, n, k):
    graph = {i: [] for i in range(1, n + 1)}
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {i: float('inf') for i in range(1, n + 1)}
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for neighbor, w in graph[node]:
            if d + w < dist[neighbor]:
                dist[neighbor] = d + w
                heapq.heappush(heap, (dist[neighbor], neighbor))
    max_time = max(dist.values())
    return max_time if max_time < float('inf') else -1

times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
print(networkDelayTime(times, 4, 2))  # 2