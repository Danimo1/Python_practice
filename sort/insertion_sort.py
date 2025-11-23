def insertion_sort(arr):
    # 두 번째 요소(인덱스 1)부터 시작
    for i in range(1, len(arr)):
        key = arr[i] # 현재 삽입하려는 요소
        j = i - 1
        # 키 값을 정렬된 부분의 요소들과 비교하여 삽입 위치를 찾음
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j] # 요소를 한 칸씩 뒤로 민다
            j -= 1
        arr[j + 1] = key # 찾은 위치에 키 값을 삽입
    return arr

# 예시
data = [64, 34, 25, 12, 22, 11, 90]
print(f"삽입 정렬 결과: {insertion_sort(data)}")