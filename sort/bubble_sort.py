def bubble_sort(arr):
    n = len(arr)
    # 리스트의 모든 요소를 순회
    for i in range(n):
        # 이미 정렬된 마지막 요소들은 제외하고 순회
        for j in range(0, n - i - 1):
            # 인접한 두 요소를 비교
            if arr[j] > arr[j + 1]:
                # 순서가 맞지 않으면 자리를 바꿈 (swap)
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 예시
data = [64, 34, 25, 12, 22, 11, 90]
print(f"버블 정렬 결과: {bubble_sort(data)}")