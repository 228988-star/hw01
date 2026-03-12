"""八皇后问题求解器的单元测试"""
import pytest
from src.eight_queens import is_safe, solve_eight_queens

def test_is_safe():
    """测试is_safe函数的正确性"""
    # 测试1：同一列冲突（第0行列0，第1行列0 → 冲突）
    board = [0, -1, -1, -1]
    assert is_safe(board, 1, 0) is False
    
    # 测试2：对角线冲突（左上-右下）→ 修正测试数据！
    # 第0行列1，第1行列2 → 行差1，列差1 → 对角线冲突
    board = [1, -1, -1, -1]
    assert is_safe(board, 1, 2) is False
    
    # 测试3：对角线冲突（右上-左下）→ 修正测试数据！
    # 第0行列2，第1行列1 → 行差1，列差1 → 对角线冲突
    board = [2, -1, -1, -1]
    assert is_safe(board, 1, 1) is False
    
    # 测试4：安全位置（无冲突）
    board = [0, -1, -1, -1]
    assert is_safe(board, 1, 2) is True

def test_solve_eight_queens_boundary():
    """测试边界条件"""
    # n=0，返回空列表
    assert solve_eight_queens(0) == []
    # n=1，只有1种解法
    assert len(solve_eight_queens(1)) == 1
    # n=2，无解
    assert solve_eight_queens(2) == []
    # n=3，无解
    assert solve_eight_queens(3) == []

def test_solve_eight_queens_normal():
    """测试正常场景（n=8）"""
    solutions = solve_eight_queens(8)
    # 八皇后问题已知有92种解法
    assert len(solutions) == 92
    # 验证第一个解的合法性（随机抽测）
    first_solution = solutions[0]
    for row1 in range(8):
        for row2 in range(row1 + 1, 8):
            col1 = first_solution[row1]
            col2 = first_solution[row2]
            # 同一列冲突
            assert col1 != col2
            # 对角线冲突
            assert abs(col1 - col2) != abs(row1 - row2)

if __name__ == "__main__":
    pytest.main(["-v", "tests/test_eight_queens.py"])