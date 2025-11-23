import heapq

class PriorityQueue:
    """heapq 모듈을 이용한 우선순위 큐 (최소 힙 기반)"""
    def __init__(self):
        self.items = []

    def is_empty(self):
        return not self.items

    def push(self, item, priority):
        """우선순위와 함께 데이터 추가 (낮은 숫자가 높은 우선순위)"""
        # 튜플 형태로 (우선순위, 데이터)를 저장
        heapq.heappush(self.items, (priority, item))

    def pop(self):
        """가장 우선순위가 높은 데이터 제거 및 반환"""
        if not self.is_empty():
            return heapq.heappop(self.items)[1] # 데이터만 반환
        return "PriorityQueue is empty"

# 사용 예시
pq = PriorityQueue()
pq.push("Task 1", 3)
pq.push("Task 2", 1) # 우선순위가 가장 높음
pq.push("Task 3", 2)

print(f"pop된 데이터: {pq.pop()}") # Task 2
print(f"pop된 데이터: {pq.pop()}") # Task 3