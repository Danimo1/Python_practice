def greedy_coin_change(amount, coins):
    """
    탐욕 알고리즘을 이용한 거스름돈 문제 해결.
    가장 가치가 큰 동전부터 사용하여 동전 개수를 최소화한다.
    
    Args:
        amount (int): 거슬러 줄 총액.
        coins (list): 사용 가능한 동전 종류 (내림차순 정렬).
        
    Returns:
        dict: 사용된 동전의 종류와 개수.
    """
    coins.sort(reverse=True) # 혹시 모를 경우를 대비해 내림차순 정렬
    change = {}
    
    for coin in coins:
        if amount == 0:
            break
            
        count = amount // coin # 해당 동전을 최대한 몇 개 사용할 수 있는지 계산
        if count > 0:
            change[coin] = count
            amount -= coin * count # 남은 금액 업데이트
            
    return change

# 예시
total_amount = 870
coin_types = [500, 100, 50, 10]
result = greedy_coin_change(total_amount, coin_types)

print(f"{total_amount}원을 거슬러주기 위한 최소 동전 개수 (탐욕법):")
for coin, count in result.items():
    print(f"{coin}원: {count}개")