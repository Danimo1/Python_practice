class HashTable:
    """간단한 해시 테이블 구현 (충돌 해결: 체이닝 방식)"""
    def __init__(self, size=10):
        self.size = size
        # 각 버킷(슬롯)을 리스트로 초기화 (체이닝)
        self.table = [[] for _ in range(self.size)]

    def _hash_function(self, key):
        """간단한 해시 함수"""
        return hash(key) % self.size

    def put(self, key, value):
        """키와 값을 테이블에 저장"""
        index = self._hash_function(key)
        bucket = self.table[index]
        
        # 이미 키가 존재하는 경우 값 업데이트
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        # 새로운 키-값 쌍 추가
        bucket.append((key, value))

    def get(self, key):
        """키에 해당하는 값 반환"""
        index = self._hash_function(key)
        bucket = self.table[index]
        
        for k, v in bucket:
            if k == key:
                return v
        return None # 키가 존재하지 않음

# 사용 예시
ht = HashTable()
ht.put('name', 'Alice')
ht.put('age', 25)
ht.put('city', 'New York')

print(f"name: {ht.get('name')}")
print(f"age: {ht.get('age')}")