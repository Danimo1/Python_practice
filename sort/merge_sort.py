def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # 1. 분할 (Divide)
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # 2. 정복 (Conquer and Merge)
    i, j, k = 0, 0, 0
    merged_arr = [0] * len(arr) # 임시 배열

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged_arr[k] = left[i]
            i += 1
        else:
            merged_arr[k] = right[j]
            j += 1
        k += 1

    # 남은 요소들 처리
    while i < len(left):
        merged_arr[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        merged_arr[k] = right[j]
        j += 1
        k += 1
        
    return merged_arr

# 예시
data = [64, 34, 25, 12, 22, 11, 90]
print(f"합병 정렬 결과: {merge_sort(data)}")