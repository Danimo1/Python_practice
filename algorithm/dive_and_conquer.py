def merge_sort(arr):
    """
    분할 정복을 이용한 합병 정렬.
    """
    if len(arr) <= 1:
        return arr

    # 1. 분할 (Divide)
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # 2. 정복 및 합병 (Conquer and Merge)
    merged_arr = []
    left_idx, right_idx = 0, 0
    
    while left_idx < len(left_half) and right_idx < len(right_half):
        if left_half[left_idx] < right_half[right_idx]:
            merged_arr.append(left_half[left_idx])
            left_idx += 1
        else:
            merged_arr.append(right_half[right_idx])
            right_idx += 1

    # 남은 요소들을 모두 추가
    merged_arr.extend(left_half[left_idx:])
    merged_arr.extend(right_half[right_idx:])
    
    return merged_arr

# 예시
data = [38, 27, 43, 3, 9, 82, 10]
print(f"\n합병 정렬 결과 (분할 정복): {merge_sort(data)}")