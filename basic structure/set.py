# 세트 생성 (중복된 'apple'은 하나만 저장됨)
fruits_set = {'apple', 'banana', 'cherry', 'apple'}
print(f"초기 세트: {fruits_set}")

# 요소 추가 (add)
fruits_set.add('orange')
print(f"'orange' 추가 후: {fruits_set}")

# 요소 삭제 (remove)
fruits_set.remove('banana')
print(f"'banana' 삭제 후: {fruits_set}")

# 집합 연산
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# 합집합
print(f"합집합: {set_a | set_b}")

# 교집합
print(f"교집합: {set_a & set_b}")

# 차집합
print(f"차집합 (A - B): {set_a - set_b}")
#세트는 순서가 없고, 중복된 값을 허용하지 않는 데이터의 모음입니다. 
# 주로 데이터의 중복을 제거하거나, 합집합, 교집합과 같은 집합 연산에 사용됩니다. 
# 중괄호({})를 사용하여 생성하지만, 빈 세트를 만들 때는 set() 함수를 사용해야 합니다.