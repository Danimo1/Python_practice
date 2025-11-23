# 리스트 생성
fruits = ['apple', 'banana', 'cherry']
print(f"초기 리스트: {fruits}")
fruits.append('orange')
print(f"'orange' 추가 후: {fruits}")
print(f"첫 번째 요소: {fruits[0]}")
fruits[1] = 'blueberry'
print(f"'banana'를 'blueberry'로 수정 후: {fruits}")
fruits.remove('cherry')
print(f"'cherry' 삭제 후: {fruits}")
fruits.append('peer')
fruits.append('grape')
print(f"리스트의 길이: {len(fruits)}")
print(fruits)
print(fruits[:2])
print(fruits[3:])
print(fruits[::2])

# 리스트는 순서가 있는 데이터의 모음으로, 수정, 추가, 삭제가 가능함. 대괄호로 생성

