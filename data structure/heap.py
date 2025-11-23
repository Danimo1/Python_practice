import heapq

class MinHeap:
    """heapq 모듈을 이용한 최소 힙 구현"""
    def __init__(self):
        self.heap = []

    def push(self, item):
        """힙에 데이터 추가"""
        heapq.heappush(self.heap, item)

    def pop(self):
        """힙에서 가장 작은 데이터(루트) 제거 및 반환"""
        if self.heap:
            return heapq.heappop(self.heap)
        return "Heap is empty"

    def peek(self):
        """힙의 가장 작은 데이터 확인"""
        if self.heap:
            return self.heap[0]
        return "Heap is empty"

# 사용 예시
h = MinHeap()
h.push(4)
h.push(1)
h.push(7)
h.push(3)

print(f"현재 힙 상태: {h.heap}") # 내부적으로 힙 속성을 만족하는 리스트
print(f"가장 작은 값: {h.peek()}")
print(f"pop된 데이터: {h.pop()}") # 1
print(f"pop 이후 힙 상태: {h.heap}")