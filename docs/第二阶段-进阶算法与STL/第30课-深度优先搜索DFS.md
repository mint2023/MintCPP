# 第29课：深度优先搜索（DFS）

## 课程信息
- 课时：2课时
- 难度：中等偏难
- 类型：搜索算法
- 目标：掌握DFS的递归实现和回溯法

## 教学目标
1. 理解深度优先搜索的概念
2. 掌握DFS的递归实现
3. 理解回溯法的思想
4. 掌握剪枝优化技巧
5. 能够识别DFS问题
6. 掌握DFS的时间空间复杂度分析

## 知识点清单
- DFS基本概念
- 递归实现DFS
- 回溯法框架
- 剪枝策略
- 状态标记与恢复
- 路径记录
- DFS应用场景

---

## 一、DFS基本概念

### 1.1 什么是DFS

**深度优先搜索（Depth-First Search, DFS）**：
- 从起点开始，沿着一条路径尽可能深入
- 直到无法继续或找到目标
- 然后回溯，尝试其他路径

**类比：** 走迷宫时，一直往前走直到死路，然后退回分叉口选择其他路径。

### 1.2 DFS的特点

| 特点 | 说明 |
|------|------|
| 实现方式 | 递归（隐式栈）或显式栈 |
| 空间复杂度 | O(h)，h为深度 |
| 完备性 | 在有限空间内完备 |
| 最优性 | 不保证最优 |
| 适用场景 | 路径搜索、组合问题、排列问题 |

### 1.3 DFS vs BFS

| 特性 | DFS | BFS |
|------|-----|-----|
| 搜索策略 | 深度优先 | 广度优先 |
| 数据结构 | 栈（递归） | 队列 |
| 空间复杂度 | O(h) | O(w) |
| 路径 | 不保证最短 | 保证最短 |
| 应用 | 路径存在性、组合 | 最短路径 |

---

## 二、DFS递归实现

### 2.1 DFS基本模板

```cpp
// DFS递归模板
void dfs(当前状态) {
    // 1. 终止条件
    if (到达终点 || 满足条件) {
        处理结果;
        return;
    }

    // 2. 剪枝（可选）
    if (不满足约束条件) {
        return;
    }

    // 3. 遍历所有选择
    for (每个可能的选择) {
        // 做选择
        标记状态;

        // 递归搜索
        dfs(下一个状态);

        // 撤销选择（回溯）
        恢复状态;
    }
}
```

### 2.2 例题：数组中所有子集的和

**题目描述：** 给定一个包含n个正整数的数组，计算该数组所有可能子集的元素和的总和。每个元素可以选择包含或不包含在子集中。输入一个整数数组（1 ≤ n ≤ 20，1 ≤ arr[i] ≤ 100），输出所有子集的和的总和。示例：输入数组{1, 2}，有4个子集：{}和为0、{1}和为1、{2}和为2、{1,2}和为3，总和为0+1+2+3=6。

```cpp
#include <iostream>
using namespace std;

int arr[] = {1, 2, 3, 4};
int n = 4;
int totalSum = 0;

void dfs(int index, int currentSum) {
    // 终止条件：遍历完所有元素
    if (index == n) {
        totalSum += currentSum;
        return;
    }

    // 选择1：不选当前元素
    dfs(index + 1, currentSum);

    // 选择2：选择当前元素
    dfs(index + 1, currentSum + arr[index]);
}

int main() {
    dfs(0, 0);
    cout << "所有子集的和：" << totalSum << endl;
    return 0;
}
```

### 2.3 例题：数字拆分

**题目描述：** 将正整数n拆分成若干正整数的和，输出所有可能的拆分方案。为避免重复，要求拆分中的数字按非递减顺序排列。输入一个正整数n（1 ≤ n ≤ 20），输出所有拆分方案，每个方案一行。示例：输入4，输出：1+1+1+1、1+1+2、1+3、2+2、4共5种方案。

```cpp
#include <iostream>
#include <vector>
using namespace std;

vector<int> path;

// n: 待拆分的数, start: 最小使用的数字
void dfs(int n, int start) {
    if (n == 0) {
        // 输出一个拆分方案
        for (int i = 0; i < path.size(); i++) {
            if (i > 0) cout << "+";
            cout << path[i];
        }
        cout << endl;
        return;
    }

    // 从start开始尝试每个数字
    for (int i = start; i <= n; i++) {
        path.push_back(i);
        dfs(n - i, i);  // 保证非递减，避免重复
        path.pop_back();
    }
}

int main() {
    int n = 5;
    cout << n << "的所有拆分方案：" << endl;
    dfs(n, 1);
    return 0;
}
```

---

## 三、回溯法

### 3.1 什么是回溯

**回溯法（Backtracking）**：
- DFS的一种特殊形式
- 在搜索过程中记录选择
- 遇到死路时撤销选择，尝试其他路径
- 核心：**做选择 → 递归 → 撤销选择**

### 3.2 回溯法框架

```cpp
vector<结果类型> result;
vector<当前路径类型> path;

void backtrack(参数) {
    // 1. 终止条件
    if (满足条件) {
        result.push_back(path);
        return;
    }

    // 2. 遍历所有选择
    for (选择 in 选择列表) {
        // 做选择
        path.push_back(选择);

        // 递归
        backtrack(新参数);

        // 撤销选择
        path.pop_back();
    }
}
```

### 3.3 例题：全排列

**问题：** 给定数组，输出所有排列。

```cpp
#include <vector>
#include <iostream>
using namespace std;

vector<vector<int>> result;
vector<int> path;
bool used[10];

void backtrack(vector<int>& nums) {
    // 终止条件：路径长度等于数组长度
    if (path.size() == nums.size()) {
        result.push_back(path);
        return;
    }

    // 遍历所有选择
    for (int i = 0; i < nums.size(); i++) {
        if (used[i]) continue;  // 已使用，跳过

        // 做选择
        path.push_back(nums[i]);
        used[i] = true;

        // 递归
        backtrack(nums);

        // 撤销选择
        path.pop_back();
        used[i] = false;
    }
}

vector<vector<int>> permute(vector<int>& nums) {
    result.clear();
    path.clear();
    fill(used, used + 10, false);

    backtrack(nums);
    return result;
}

int main() {
    vector<int> nums = {1, 2, 3};
    auto perms = permute(nums);

    // 输出所有排列
    for (auto& perm : perms) {
        for (int num : perm) {
            cout << num << " ";
        }
        cout << endl;
    }

    return 0;
}
```

### 3.4 例题：组合

**问题：** 从n个数中选k个数的所有组合。

```cpp
vector<vector<int>> result;
vector<int> path;

void backtrack(int n, int k, int start) {
    // 终止条件
    if (path.size() == k) {
        result.push_back(path);
        return;
    }

    // 剪枝：剩余元素不够
    if (n - start + 1 < k - path.size()) {
        return;
    }

    // 遍历选择
    for (int i = start; i <= n; i++) {
        // 做选择
        path.push_back(i);

        // 递归（注意：从i+1开始，避免重复）
        backtrack(n, k, i + 1);

        // 撤销选择
        path.pop_back();
    }
}

vector<vector<int>> combine(int n, int k) {
    result.clear();
    path.clear();

    backtrack(n, k, 1);
    return result;
}
```

### 3.5 例题：子集

**问题：** 给定数组，求所有子集。

```cpp
vector<vector<int>> result;
vector<int> path;

void backtrack(vector<int>& nums, int start) {
    // 每个状态都是一个子集
    result.push_back(path);

    // 遍历选择
    for (int i = start; i < nums.size(); i++) {
        // 做选择
        path.push_back(nums[i]);

        // 递归
        backtrack(nums, i + 1);

        // 撤销选择
        path.pop_back();
    }
}

vector<vector<int>> subsets(vector<int>& nums) {
    result.clear();
    path.clear();

    backtrack(nums, 0);
    return result;
}
```

---

## 四、迷宫问题

### 4.1 基本迷宫搜索

```cpp
const int MAXN = 105;
int maze[MAXN][MAXN];  // 迷宫，0表示通路，1表示墙
bool visited[MAXN][MAXN];
int n, m;  // 迷宫大小

// 四个方向：上、右、下、左
int dx[] = {-1, 0, 1, 0};
int dy[] = {0, 1, 0, -1};

bool dfs(int x, int y, int endX, int endY) {
    // 到达终点
    if (x == endX && y == endY) {
        return true;
    }

    // 标记当前位置
    visited[x][y] = true;

    // 尝试四个方向
    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];

        // 检查边界和障碍
        if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
            maze[nx][ny] == 0 && !visited[nx][ny]) {

            if (dfs(nx, ny, endX, endY)) {
                return true;
            }
        }
    }

    return false;
}
```

### 4.2 记录路径的迷宫搜索

```cpp
struct Point {
    int x, y;
};

vector<Point> path;
vector<Point> bestPath;
bool found = false;

void dfs(int x, int y, int endX, int endY) {
    // 到达终点
    if (x == endX && y == endY) {
        path.push_back({x, y});

        // 更新最优路径
        if (!found || path.size() < bestPath.size()) {
            bestPath = path;
            found = true;
        }

        path.pop_back();
        return;
    }

    // 标记
    visited[x][y] = true;
    path.push_back({x, y});

    // 尝试四个方向
    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];

        if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
            maze[nx][ny] == 0 && !visited[nx][ny]) {

            dfs(nx, ny, endX, endY);
        }
    }

    // 回溯
    visited[x][y] = false;
    path.pop_back();
}
```

---

## 五、剪枝优化

### 5.1 可行性剪枝

```cpp
// 例：N皇后问题
bool isValid(vector<string>& board, int row, int col, int n) {
    // 检查列
    for (int i = 0; i < row; i++) {
        if (board[i][col] == 'Q') return false;
    }

    // 检查左上对角线
    for (int i = row - 1, j = col - 1; i >= 0 && j >= 0; i--, j--) {
        if (board[i][j] == 'Q') return false;
    }

    // 检查右上对角线
    for (int i = row - 1, j = col + 1; i >= 0 && j < n; i--, j++) {
        if (board[i][j] == 'Q') return false;
    }

    return true;
}

void backtrack(vector<string>& board, int row, int n) {
    if (row == n) {
        result.push_back(board);
        return;
    }

    for (int col = 0; col < n; col++) {
        // 剪枝：不合法的位置直接跳过
        if (!isValid(board, row, col, n)) continue;

        board[row][col] = 'Q';
        backtrack(board, row + 1, n);
        board[row][col] = '.';
    }
}
```

### 5.2 最优性剪枝

```cpp
// 例：组合总和问题
int bestSum = INT_MAX;

void backtrack(vector<int>& nums, int target, int start, int currentSum) {
    // 最优性剪枝：当前和已经超过最优解
    if (currentSum >= bestSum) {
        return;
    }

    if (target == 0) {
        bestSum = min(bestSum, currentSum);
        return;
    }

    for (int i = start; i < nums.size(); i++) {
        if (nums[i] > target) continue;

        backtrack(nums, target - nums[i], i + 1, currentSum + 1);
    }
}
```

### 5.3 记忆化搜索

```cpp
// 使用map记录已计算的状态
map<State, Result> memo;

Result dfs(State state) {
    // 检查是否已计算
    if (memo.count(state)) {
        return memo[state];
    }

    // 终止条件
    if (满足条件) {
        return 结果;
    }

    // 递归计算
    Result result = ...;

    // 记忆化
    memo[state] = result;
    return result;
}
```

---

## 六、经典DFS问题

### 6.1 岛屿数量

**问题：** 计算二维网格中岛屿的数量。

```cpp
int n, m;
char grid[MAXN][MAXN];
bool visited[MAXN][MAXN];

int dx[] = {-1, 0, 1, 0};
int dy[] = {0, 1, 0, -1};

void dfs(int x, int y) {
    visited[x][y] = true;

    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];

        if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
            grid[nx][ny] == '1' && !visited[nx][ny]) {
            dfs(nx, ny);
        }
    }
}

int numIslands() {
    int count = 0;

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == '1' && !visited[i][j]) {
                dfs(i, j);
                count++;
            }
        }
    }

    return count;
}
```

### 6.2 单词搜索

**问题：** 在二维网格中搜索单词。

```cpp
bool exist(vector<vector<char>>& board, string word) {
    int n = board.size(), m = board[0].size();

    function<bool(int, int, int)> dfs = [&](int x, int y, int pos) {
        if (pos == word.length()) return true;

        if (x < 0 || x >= n || y < 0 || y >= m ||
            board[x][y] != word[pos]) {
            return false;
        }

        char temp = board[x][y];
        board[x][y] = '#';  // 标记已访问

        bool found = dfs(x - 1, y, pos + 1) ||
                     dfs(x + 1, y, pos + 1) ||
                     dfs(x, y - 1, pos + 1) ||
                     dfs(x, y + 1, pos + 1);

        board[x][y] = temp;  // 恢复
        return found;
    };

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (dfs(i, j, 0)) return true;
        }
    }

    return false;
}
```

---

## 七、N皇后问题

### 7.1 问题描述

在n×n的棋盘上放置n个皇后，使得任意两个皇后都不在同一行、同一列、同一对角线上。

### 7.2 完整实现

```cpp
#include <iostream>
#include <vector>
#include <string>
using namespace std;

vector<vector<string>> result;

bool isValid(vector<string>& board, int row, int col, int n) {
    // 检查列
    for (int i = 0; i < row; i++) {
        if (board[i][col] == 'Q') return false;
    }

    // 检查左上对角线
    for (int i = row - 1, j = col - 1; i >= 0 && j >= 0; i--, j--) {
        if (board[i][j] == 'Q') return false;
    }

    // 检查右上对角线
    for (int i = row - 1, j = col + 1; i >= 0 && j < n; i--, j++) {
        if (board[i][j] == 'Q') return false;
    }

    return true;
}

void backtrack(vector<string>& board, int row, int n) {
    if (row == n) {
        result.push_back(board);
        return;
    }

    for (int col = 0; col < n; col++) {
        if (!isValid(board, row, col, n)) continue;

        board[row][col] = 'Q';
        backtrack(board, row + 1, n);
        board[row][col] = '.';
    }
}

vector<vector<string>> solveNQueens(int n) {
    result.clear();
    vector<string> board(n, string(n, '.'));
    backtrack(board, 0, n);
    return result;
}

int main() {
    int n = 4;
    auto solutions = solveNQueens(n);

    cout << n << "皇后问题共有 " << solutions.size() << " 种解法：" << endl;

    for (int idx = 0; idx < solutions.size(); idx++) {
        cout << "\n解法 " << idx + 1 << ":" << endl;
        for (auto& row : solutions[idx]) {
            cout << row << endl;
        }
    }

    return 0;
}
```

---

## 八、课堂练习

### 练习1：全排列

输出n个数的所有排列。

### 练习2：组合问题

从n个数中选k个数的所有组合。

### 练习3：迷宫路径计数

计算迷宫中从起点到终点的所有路径数量。

---

## 九、作业

### 基础题
1. 全排列（LeetCode 46）
2. 子集（LeetCode 78）
3. 组合（LeetCode 77）

### 进阶题
1. N皇后问题（LeetCode 51）
2. 岛屿数量（LeetCode 200）
3. 单词搜索（LeetCode 79）

### 挑战题
1. 解数独（LeetCode 37）
2. 组合总和（LeetCode 39）
3. 分割回文串（LeetCode 131）

---

## 十、参考资源

1. LeetCode 46. 全排列
2. LeetCode 78. 子集
3. LeetCode 51. N皇后
4. LeetCode 200. 岛屿数量
5. 《算法竞赛进阶指南》- 搜索专题

---

## 课后思考

1. DFS和递归的关系是什么？
2. 如何判断一个问题需要回溯？
3. 剪枝为什么能提高效率？
4. DFS的时间复杂度如何分析？

---

**下节预告：** 第25课将学习广度优先搜索（BFS），掌握层序遍历和最短路径问题的解法。
