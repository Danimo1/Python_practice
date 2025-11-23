class Stack:
    """리스트를 이용한 스택 구현"""
    def __init__(self):
        # 내부적으로 리스트를 사용하여 데이터를 저장
        self.items = []

    def is_empty(self):
        """스택이 비어있는지 확인"""
        return not self.items

    def push(self, item):
        """스택에 데이터 추가"""
        self.items.append(item)

    def pop(self):
        """스택의 가장 마지막 데이터 제거 및 반환"""
        if not self.is_empty():
            return self.items.pop()
        return "Stack is empty"

    def peek(self):
        """스택의 가장 마지막 데이터 확인 (제거하지 않음)"""
        if not self.is_empty():
            return self.items[-1]
        return "Stack is empty"

    def size(self):
        """스택의 크기 반환"""
        return len(self.items)

# 사용 예시
s = Stack()
s.push(10)
s.push(20)
s.push(30)
print(f"현재 스택: {s.items}")
print(f"가장 마지막 데이터: {s.peek()}")
print(f"pop된 데이터: {s.pop()}")
print(f"pop 이후 스택: {s.items}")