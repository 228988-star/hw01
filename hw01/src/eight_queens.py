"""八皇后问题求解器，基于回溯法实现"""

def is_safe(board, row, col):
    """
    判断在指定行和列放置皇后是否安全
    :param board: 已放置皇后的棋盘，list[int]，board[i]表示第i行皇后的列索引
    :param row: 当前要放置皇后的行
    :param col: 当前要放置皇后的列
    :return: 布尔值，安全返回True，否则False
    """
    # 检查同一列
    for i in range(row):
        if board[i] == col:
            return False
    # 检查左上到右下对角线（修复：调整判断逻辑，新手更容易理解）
    for i in range(row):
        if abs(i - row) == abs(board[i] - col):
            return False
    return True

def backtrack(row, board, result, n):  # 关键修复：去掉默认参数n=8
    """
    回溯递归函数
    :param row: 当前处理的行
    :param board: 临时棋盘
    :param result: 存储所有合法解的列表
    :param n: 棋盘大小（必须传参，不再用默认值）
    """
    if row == n:
        result.append(board.copy())
        return
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            backtrack(row + 1, board, result, n)  # 传n参数
            board[row] = -1  # 回溯

def solve_eight_queens(n=8):
    """
    求解八皇后问题的主函数
    :param n: 棋盘大小，默认8
    :return: 所有合法的棋盘布局列表
    """
    if n < 1:
        return []
    board = [-1] * n
    result = []
    backtrack(0, board, result, n)  # 把n传给backtrack
    return result

if __name__ == "__main__":
    solutions = solve_eight_queens()
    print(f"八皇后问题共有 {len(solutions)} 种解法")
    # 打印第一种解法示例
    if solutions:
        print("第一种解法（行索引对应列索引）：", solutions[0])