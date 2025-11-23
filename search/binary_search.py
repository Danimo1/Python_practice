def binary_search(arr, target):
    """정렬된 리스트에서 범위를 절반씩 줄여가며 탐색 (재귀 방식)"""
    def search_recursive(low, high):
        if low > high:
            return -1 # 탐색 실패

        mid = (low + high) // 2 # 중간 인덱스

        if arr[mid] == target:
            return mid # 목표 값 찾음
        elif arr[mid] > target:
            # 중간 값이 목표 값보다 크면 왼쪽 부분 탐색
            return search_recursive(low, mid - 1)
        else:
            # 중간 값이 목표 값보다 작으면 오른쪽 부분 탐색
            return search_recursive(mid + 1, high)
    
    return search_recursive(0, len(arr) - 1)

# 예시
priority_data = [11, 23, 22, 25, 47, 64, 90] 
priority_data.sort()
data = priority_data

target = 25
print(f"이진 탐색 결과 (인덱스): {binary_search(data, target)}")