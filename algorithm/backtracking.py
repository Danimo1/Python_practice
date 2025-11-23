def solve_n_queens(n):
    """
    N-Queens 문제 해결을 위한 메인 함수 (백트래킹 사용).
    """
    solutions = []
    # 각 열(col)에 위치한 퀸의 행(row) 위치를 저장. 예: board[0]=1 -> 0열 1행에 퀸
    board = [-1] * n

    def is_safe(row, col):
        """현재 위치 (row, col)에 퀸을 놓을 수 있는지 검사"""
        for prev_col in range(col):
            prev_row = board[prev_col]
            # 같은 행에 있거나 대각선 상에 있는지 확인
            if prev_row == row or abs(prev_row - row) == abs(prev_col - col):
                return False
        return True

    def backtrack(col):
        """백트래킹을 수행하는 재귀 함수"""
        # 모든 열에 퀸을 성공적으로 배치한 경우
        if col == n:
            solutions.append(list(board))
            return

        # 현재 열(col)의 모든 행(row)에 퀸을 놓아본다
        for row in range(n):
            if is_safe(row, col):
                board[col] = row # 퀸을 놓는다
                backtrack(col + 1) # 다음 열로 이동
                # 다음 열에서 해를 찾지 못했으므로, 현재 퀸의 위치를 초기화 (백트래킹)
                # board[col] = -1 (이 줄은 다음 루프에서 덮어쓰므로 생략 가능)

    backtrack(0) # 0번 열부터 시작
    return solutions

# 예시 (4x4 체스판)
n_queens = 4
solutions = solve_n_queens(n_queens)

print(f"\n{n_queens}-Queens 문제의 해 (백트래킹):")
for sol in solutions:
    print(sol)