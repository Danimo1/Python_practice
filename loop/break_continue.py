for i in range(10):
    if i == 5:
        print("5를 찾았으므로 중단합니다.")
        break # 루프 즉시 종료
    print(i)


for i in range(10):
    if i % 2 == 0: # 짝수이면
        continue # 현재 순서를 건너뛰고 다음 숫자로
    print(f"홀수: {i}")