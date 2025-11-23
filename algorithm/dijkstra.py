import heapq

def dijkstra(graph, start):
    """
    다익스트라 알고리즘 구현.
    
    Args:
        graph (dict): 그래프 정보. {'A': {'B': 8, 'C': 1}, ...} 형태.
        start (str): 시작 정점.
        
    Returns:
        dict: 시작 정점으로부터 모든 다른 정점까지의 최단 거리.
    """
    # 1. 초기화
    # 모든 정점까지의 거리를 무한대로 초기화
    distances = {node: float('inf') for node in graph}
    distances[start] = 0 # 시작 정점의 거리는 0
    
    # 2. 우선순위 큐 생성 및 시작 정점 추가
    # 큐에는 (거리, 정점) 튜플이 저장됨
    priority_queue = [(0, start)]

    # 3. 큐가 빌 때까지 반복
    while priority_queue:
        # 현재 가장 거리가 짧은 노드를 꺼냄
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # 이미 처리된 노드라면 건너뛰기
        # (큐에는 같은 노드의 더 긴 경로가 남아있을 수 있음)
        if current_distance > distances[current_node]:
            continue

        # 현재 노드와 인접한 노드들을 확인
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            
            # 현재 노드를 거쳐 가는 것이 더 짧은 경우
            if distance < distances[neighbor]:
                distances[neighbor] = distance # 거리 갱신
                heapq.heappush(priority_queue, (distance, neighbor)) # 우선순위 큐에 추가
                
    return distances

# 예시 그래프
my_graph = {
    'A': {'B': 8, 'C': 1, 'D': 2},
    'B': {},
    'C': {'B': 5, 'D': 2},
    'D': {'E': 3, 'F': 5},
    'E': {'F': 1},
    'F': {'A': 5}
}

# 'A'에서 시작
shortest_paths = dijkstra(my_graph, 'A')
print(f"'A'에서 출발하는 최단 경로: {shortest_paths}")