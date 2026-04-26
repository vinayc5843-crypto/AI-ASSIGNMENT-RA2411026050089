# GPS Route Finder A* Algorithm
import heapq

def astar(graph, start, goal, heuristics):
    pq = [(heuristics[start], start, 0, [])]
    visited = set()
    while pq:
        f, current, g, path = heapq.heappop(pq)
        if current == goal: return path + [current], g
        if current in visited: continue
        visited.add(current)
        for n, cost in graph.get(current, {}).items():
            new_g = g + cost
            heapq.heappush(pq, (new_g + heuristics.get(n, 0), n, new_g, path + [current]))
    return None, float('inf')

if __name__ == "__main__":
    graph = {'A': {'B': 1, 'C': 4}, 'B': {'A': 1, 'D': 2, 'E': 5}, 'C': {'A': 4, 'D': 1}, 'D': {'B': 2, 'C': 1, 'F': 3}, 'E': {'B': 5, 'F': 1}, 'F': {'D': 3, 'E': 1}}
    heuristics = {'A': 6, 'B': 4, 'C': 4, 'D': 2, 'E': 1, 'F': 0}
    path, cost = astar(graph, 'A', 'F', heuristics)
    print(f"Path: {path}, Cost: {cost}")
