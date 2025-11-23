from collections import deque

def bfs(graph, start_node):
    """그래프에서 너비 우선 탐색 (큐 방식)"""
    visited = {start_node}
    queue = deque([start_node])

    while queue:
        node = queue.popleft() # 큐의 앞에서 노드를 꺼냄
        print(node, end=' ')

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor) # 방문하지 않은 이웃 노드를 큐에 추가

# 예시 (위의 DFS와 동일한 그래프 사용)
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
print("너비 우선 탐색(BFS) 결과:", end=" ")
bfs(graph, 'A')
print()