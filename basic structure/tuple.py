# 튜플 생성
colors = ('red', 'green', 'blue')
print(f"초기 튜플: {colors}")

# 요소 접근 (indexing)
print(f"두 번째 요소: {colors[1]}")

# 튜플은 수정이나 삭제가 불가능합니다.
# colors[0] = 'yellow'  # 이 코드는 TypeError를 발생시킵니다.

# 튜플 길이 확인
print(f"튜플의 길이: {len(colors)}")

# 튜플은 주로 함수의 반환 값이나 변하지 않는 데이터 묶음에 사용됩니다.
# 소괄호를 이용해 생성