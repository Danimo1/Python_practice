class Node:
    """링크드 리스트의 각 노드를 표현하는 클래스"""
    def __init__(self, data):
        self.data = data
        self.next = None # 다음 노드를 가리키는 포인터

class SinglyLinkedList:
    """단일 링크드 리스트 구현"""
    def __init__(self):
        self.head = None # 리스트의 시작 노드

    def append(self, data):
        """리스트의 끝에 새 노드 추가"""
        new_node = Node(data)
        if self.head is None: # 리스트가 비어있으면
            self.head = new_node
            return
        
        # 리스트의 끝까지 이동
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def delete(self, data):
        """특정 데이터를 가진 노드 삭제"""
        current_node = self.head
        
        # head 노드를 삭제하는 경우
        if current_node and current_node.data == data:
            self.head = current_node.next
            current_node = None
            return

        # 중간 노드를 삭제하는 경우
        prev_node = None
        while current_node and current_node.data != data:
            prev_node = current_node
            current_node = current_node.next
        
        if current_node is None: # 데이터가 리스트에 없는 경우
            return

        prev_node.next = current_node.next
        current_node = None

    def display(self):
        """리스트의 모든 노드 데이터 출력"""
        elements = []
        current_node = self.head
        while current_node:
            elements.append(current_node.data)
            current_node = current_node.next
        print(" -> ".join(map(str, elements)))

# 사용 예시
ll = SinglyLinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
print("초기 리스트:")
ll.display()

ll.delete(2)
print("2 삭제 후 리스트:")
ll.display()