# 메모이제이션을 위한 캐시(저장소)
memo = {}

def fibonacci_dp(n):
    """
    동적 프로그래밍(메모이제이션)을 이용한 피보나치 수열 계산.
    
    Args:
        n (int): 구하고자 하는 피보나치 수열의 항.
        
    Returns:
        int: n번째 피보나치 수.
    """
    # 이미 계산한 값이면 캐시에서 바로 반환
    if n in memo:
        return memo[n]
    
    # 기본 베이스 케이스
    if n <= 1:
        return n
        
    # 재귀적으로 계산하고 그 결과를 캐시에 저장
    result = fibonacci_dp(n - 1) + fibonacci_dp(n - 2)
    memo[n] = result
    
    return result

# 예시
target_n = 10
print(f"\n{target_n}번째 피보나치 수 (DP): {fibonacci_dp(target_n)}")
# 캐시 확인
print(f"계산 후 저장된 값들(memoization): {memo}")