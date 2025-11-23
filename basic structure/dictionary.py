# 딕셔너리 생성
person = {
    'name': '홍길동',
    'age': 30,
    'city': '서울'
}
print(f"초기 딕셔너리: {person}")

# 값 접근 (key)
print(f"이름: {person['name']}")

# 새로운 키-값 쌍 추가
person['job'] = '개발자'
print(f"'job' 추가 후: {person}")

# 값 수정
person['age'] = 31
print(f"'age' 수정 후: {person}")

# 키-값 쌍 삭제
del person['city']
print(f"'city' 삭제 후: {person}")

# 모든 키 확인
print(f"딕셔너리의 키들: {person.keys()}")

# 모든 값 확인
print(f"딕셔너리의 값들: {person.values()}")

# key와 value를 한 쌍으로 묶어 저장함, 순서 보장 안하고, 키를 통하여 빠르게 값을 찾음
# 중괄호를 이용하여 생성