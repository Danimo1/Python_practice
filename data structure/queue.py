from collections import deque

class Queue:
    """collections.deque를 이용한 큐 구현"""
    def __init__(self):
        # 양쪽 끝에서 빠르게 추가/삭제가 가능한 deque 사용
        self.items = deque()

    def is_empty(self):
        """큐가 비어있는지 확인"""
        return not self.items

    def enqueue(self, item):
        """큐의 뒤쪽에 데이터 추가"""
        self.items.append(item)

    def dequeue(self):
        """큐의 앞쪽 데이터 제거 및 반환"""
        if not self.is_empty():
            return self.items.popleft() # 왼쪽(앞)에서 제거
        return "Queue is empty"

    def peek(self):
        """큐의 가장 앞 데이터 확인"""
        if not self.is_empty():
            return self.items[0]
        return "Queue is empty"

    def size(self):
        """큐의 크기 반환"""
        return len(self.items)

# 사용 예시
q = Queue()
q.enqueue('A')
q.enqueue('B')
q.enqueue('C')
print(f"현재 큐: {q.items}")
print(f"가장 앞 데이터: {q.peek()}")
print(f"dequeue된 데이터: {q.dequeue()}")
print(f"dequeue 이후 큐: {q.items}")