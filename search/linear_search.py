def linear_search(arr, target):
    """리스트의 처음부터 끝까지 순차적으로 탐색"""
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # 목표 값을 찾으면 인덱스 반환
    return -1 # 값을 찾지 못하면 -1 반환

# 예시
data = [3, 19, 2, 81, 44, 12, 90]
target = 44
print(f"순차 탐색 결과 (인덱스): {linear_search(data, target)}")