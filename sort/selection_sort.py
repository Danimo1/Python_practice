def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        # i번째 이후의 요소들 중 가장 작은 값의 인덱스를 찾음
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        # 찾은 가장 작은 값을 i번째 요소와 교환
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# 예시
data = [64, 34, 25, 12, 22, 11, 90]
print(f"선택 정렬 결과: {selection_sort(data)}")