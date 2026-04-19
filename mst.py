import heapq

def prim_mst(graph, start):
    visited = set()
    mst = []
    pq = [(0, start, None)]

    while pq:
        weight, node, parent = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)

        if parent:
            mst.append((parent, node, weight))

        for neighbor, w in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(pq, (w, neighbor, node))

    return mst