# AI交互日志
## 1. 生成八皇后求解器核心代码
### Prompt（2026-03-12 10:00）
需求：实现八皇后问题的回溯法求解器，要求：
1. 函数名为solve_eight_queens()，返回所有合法的棋盘布局（用列表表示，每个元素为皇后所在列索引，索引对应行）；
2. 包含辅助函数is_safe(board, row, col)判断当前位置是否可放置皇后；
3. 代码注释清晰，符合PEP8规范，放在src/eight_queens.py中。

### AI回复摘要
- 生成了基于回溯法的solve_eight_queens函数，包含is_safe辅助函数；
- 代码符合PEP8规范，注释清晰。

## 2. 生成单元测试代码
### Prompt（2026-03-12 10:15）
需求：为src/eight_queens.py编写单元测试，要求：
1. 使用pytest框架，测试文件放在tests/test_eight_queens.py；
2. 测试边界条件（n=1、n=2、n=0）、正常场景（n=8）；
3. 测试is_safe函数的正确性；
4. 确保测试覆盖核心逻辑，注释清晰。

### AI回复摘要
- 生成了pytest框架的测试用例，覆盖边界条件和核心逻辑；
- 包含is_safe函数的单独测试。

## 3. 故意引入Bug并修复
### 引入的Bug
修改is_safe函数，删除“右上到左下对角线”的检查逻辑，导致解法数量错误。

### Prompt（2026-03-12 10:30）
问题：我运行pytest测试时，test_solve_eight_queens_normal用例失败，提示八皇后解法数量不是92而是更多，且存在对角线冲突。我的is_safe函数代码如下：
[粘贴修改后的is_safe代码]
请帮我定位Bug并修复，同时说明问题原因。

### AI回复摘要
- 定位到is_safe函数缺失右上到左下对角线检查；
- 补充了对应的判断逻辑（board[i] + i == col + row），修复后测试通过。

## 4. Bug修复完整过程（关键）
### 4.1 故意引入的Bug（2026-03-12 11:00）
- 问题1：给backtrack函数设置默认参数n=8，导致测试n=1时出现索引越界（IndexError）；
- 问题2：is_safe函数的对角线判断逻辑错误（board[i] - i == col - row），导致test_is_safe测试失败；
- 引入方式：手动修改src/eight_queens.py的代码。

### 4.2 向AI工具（Claude/Cursor）发送的Prompt


### 4.3 AI工具的回复摘要
1. IndexError原因：backtrack函数的默认参数n=8覆盖了传入的n值，测试n=1时，backtrack里的循环用了n=8，导致board[1]越界；
2. test_is_safe失败原因：对角线判断逻辑不通用，board[i] - i == col - row无法检测到部分冲突；
3. 修复方案：
   - 删掉backtrack函数的默认参数n=8，改为传参；
   - 把is_safe的对角线判断改为abs(i - row) == abs(board[i] - col)；
4. 修复后的代码能通过所有测试用例。

### 4.4 验证修复结果
- 运行pytest tests/test_eight_queens.py -v，所有3个测试用例均PASSED；
- 运行src/eight_queens.py，八皇后解法数量仍为92种，核心功能正常。