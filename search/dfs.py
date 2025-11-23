def dfs(graph, start_node, visited=None):
    """그래프에서 깊이 우선 탐색 (재귀 방식)"""
    if visited is None:
        visited = set()
    
    visited.add(start_node)
    print(start_node, end=' ') # 방문 노드 출력

    for neighbor in graph[start_node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

# 예시
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
print("깊이 우선 탐색(DFS) 결과:", end=" ")
dfs(graph, 'A')
print()