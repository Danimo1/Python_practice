def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2] # 중간 값을 피벗으로 설정
    left, right, equal = [], [], []
    
    for item in arr:
        if item < pivot:
            left.append(item)
        elif item > pivot:
            right.append(item)
        else:
            equal.append(item)
            
    # 재귀적으로 정렬 후 합치기
    return quick_sort(left) + equal + quick_sort(right)

# 예시
data = [64, 34, 25, 12, 22, 11, 90]
print(f"퀵 정렬 결과: {quick_sort(data)}")