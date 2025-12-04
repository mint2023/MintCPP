# 第29课：深度优先搜索DFS - 笔记

---

## 一、核心概念

### 1. 什么是DFS

**定义：** 深度优先搜索（Depth-First Search, DFS）从起点开始，沿着一条路径尽可能深入，直到无法继续或找到目标，然后回溯，尝试其他路径。

**类比：** 走迷宫时，一直往前走直到死路，然后退回分叉口选择其他路径。

### 2. DFS的特点

| 特点 | 说明 |
|------|------|
| **实现方式** | 递归（隐式栈）或显式栈 |
| **空间复杂度** | O(h)，h为深度 |
| **完备性** | 在有限空间内完备 |
| **最优性** | 不保证最优 |
| **适用场景** | 路径搜索、组合问题、排列问题 |

### 3. DFS vs BFS

| 特性 | DFS | BFS |
|------|-----|-----|
| 搜索策略 | 深度优先 | 广度优先 |
| 数据结构 | 栈（递归） | 队列 |
| 空间复杂度 | O(h)，h为深度 | O(w)，w为宽度 |
| 路径 | 不保证最短 | 保证最短 |
| 应用 | 路径存在性、组合 | 最短路径 |

---

## 二、DFS基本模板

### 1. 通用DFS模板

```cpp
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

### 2. 回溯法框架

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

**核心思想：** 做选择 → 递归 → 撤销选择

---

## 三、关键代码示例

### 1. 数组子集和

```cpp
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

### 2. 数字拆分

```cpp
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
```

### 3. 全排列

```cpp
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
```

### 4. 组合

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

        // 递归（从i+1开始，避免重复）
        backtrack(n, k, i + 1);

        // 撤销选择
        path.pop_back();
    }
}
```

### 5. 子集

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
```

### 6. 迷宫问题（基本搜索）

```cpp
const int MAXN = 105;
int maze[MAXN][MAXN];  // 0表示通路，1表示墙
bool visited[MAXN][MAXN];
int n, m;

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

### 7. 迷宫问题（记录路径）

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

### 8. 岛屿数量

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

### 9. N皇后问题

```cpp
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
        // 剪枝：不合法的位置直接跳过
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
```

---

## 四、剪枝优化

### 1. 可行性剪枝

```cpp
// N皇后问题中，不合法的位置直接跳过
if (!isValid(board, row, col, n)) continue;
```

### 2. 最优性剪枝

```cpp
// 组合问题：剩余元素不够
if (n - start + 1 < k - path.size()) {
    return;
}
```

### 3. 记忆化搜索

```cpp
map<State, Result> memo;

Result dfs(State state) {
    // 检查是否已计算
    if (memo.count(state)) {
        return memo[state];
    }

    // 计算结果
    Result result = ...;

    // 记忆化
    memo[state] = result;
    return result;
}
```

---

## 五、重点记忆表格

### DFS问题分类

| 问题类型 | 典型问题 | 关键技巧 | 时间复杂度 |
|---------|---------|---------|-----------|
| **排列问题** | 全排列 | used数组标记 | O(n!) |
| **组合问题** | 从n选k | start参数避免重复 | O(C(n,k)) |
| **子集问题** | 所有子集 | 每个状态都保存 | O(2^n) |
| **迷宫问题** | 路径搜索 | visited标记+回溯 | O(4^(nm)) |
| **N皇后** | 棋盘放置 | 合法性检查 | O(n!) |
| **岛屿问题** | 连通块计数 | DFS标记连通块 | O(nm) |

### 回溯法检查清单

- [ ] 是否定义了result和path？
- [ ] 终止条件是否正确？
- [ ] 是否在递归前做了选择？
- [ ] 是否在递归后撤销了选择？
- [ ] 是否有剪枝优化？
- [ ] 是否避免了重复？

---

## 六、常见错误

### 1. 忘记回溯

```cpp
// 错误：没有撤销选择
void backtrack(vector<int>& nums) {
    if (path.size() == nums.size()) {
        result.push_back(path);
        return;
    }

    for (int i = 0; i < nums.size(); i++) {
        if (used[i]) continue;

        path.push_back(nums[i]);
        used[i] = true;
        backtrack(nums);
        // 缺少：path.pop_back(); used[i] = false;
    }
}

// 正确：完整的回溯
void backtrack(vector<int>& nums) {
    if (path.size() == nums.size()) {
        result.push_back(path);
        return;
    }

    for (int i = 0; i < nums.size(); i++) {
        if (used[i]) continue;

        path.push_back(nums[i]);
        used[i] = true;
        backtrack(nums);
        path.pop_back();     // 撤销选择
        used[i] = false;     // 撤销标记
    }
}
```

### 2. 迷宫问题中visited忘记恢复

```cpp
// 错误：visited标记后没有恢复
void dfs(int x, int y) {
    visited[x][y] = true;

    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];

        if (check(nx, ny)) {
            dfs(nx, ny);
        }
    }
    // 缺少：visited[x][y] = false;
}

// 正确：回溯时恢复visited
void dfs(int x, int y) {
    visited[x][y] = true;

    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];

        if (check(nx, ny)) {
            dfs(nx, ny);
        }
    }

    visited[x][y] = false;  // 回溯，恢复状态
}
```

### 3. 组合问题产生重复

```cpp
// 错误：会产生重复组合
void backtrack(int n, int k) {
    if (path.size() == k) {
        result.push_back(path);
        return;
    }

    for (int i = 1; i <= n; i++) {  // 从1开始，会重复
        path.push_back(i);
        backtrack(n, k);
        path.pop_back();
    }
}

// 正确：使用start参数避免重复
void backtrack(int n, int k, int start) {
    if (path.size() == k) {
        result.push_back(path);
        return;
    }

    for (int i = start; i <= n; i++) {  // 从start开始
        path.push_back(i);
        backtrack(n, k, i + 1);  // 下次从i+1开始
        path.pop_back();
    }
}
```

---

## 七、复杂度分析

### 时间复杂度

| 问题 | 时间复杂度 | 说明 |
|------|-----------|------|
| 全排列 | O(n!) | n个元素有n!种排列 |
| 组合C(n,k) | O(C(n,k)) | 从n个中选k个 |
| 子集 | O(2^n) | 每个元素选或不选 |
| N皇后 | O(n!) | 每行选一列 |
| 迷宫 | O(4^(nm)) | 最坏情况 |
| 岛屿数量 | O(nm) | 每个格子访问一次 |

### 空间复杂度

- **递归栈**：O(深度)
- **状态标记**：O(状态数)
- **路径存储**：O(路径长度)

---

## 八、课后作业

### 基础题

1. **LeetCode 46：全排列**
   - 题目链接：https://leetcode.cn/problems/permutations/
   - 难度：中等
   - 知识点：回溯法、全排列

2. **LeetCode 78：子集**
   - 题目链接：https://leetcode.cn/problems/subsets/
   - 难度：中等
   - 知识点：回溯法、子集

3. **LeetCode 77：组合**
   - 题目链接：https://leetcode.cn/problems/combinations/
   - 难度：中等
   - 知识点：回溯法、组合、剪枝

### 进阶题

1. **LeetCode 51：N皇后**
   - 题目链接：https://leetcode.cn/problems/n-queens/
   - 难度：困难
   - 知识点：回溯法、剪枝

2. **LeetCode 200：岛屿数量**
   - 题目链接：https://leetcode.cn/problems/number-of-islands/
   - 难度：中等
   - 知识点：DFS、连通块

3. **LeetCode 79：单词搜索**
   - 题目链接：https://leetcode.cn/problems/word-search/
   - 难度：中等
   - 知识点：DFS、回溯

### 挑战题

1. **LeetCode 37：解数独**
   - 题目链接：https://leetcode.cn/problems/sudoku-solver/
   - 难度：困难
   - 知识点：回溯法、剪枝

2. **LeetCode 131：分割回文串**
   - 题目链接：https://leetcode.cn/problems/palindrome-partitioning/
   - 难度：中等
   - 知识点：回溯法、字符串

---

## 九、学习建议

1. **理解递归与DFS的关系**
   - DFS本质上就是递归
   - 递归是实现DFS的主要方式
   - 掌握递归是学好DFS的基础

2. **掌握回溯法框架**
   - 做选择 → 递归 → 撤销选择
   - 理解何时需要回溯
   - 熟练掌握回溯的模板

3. **多练习经典问题**
   - 全排列、组合、子集（三大基础问题）
   - N皇后（经典回溯问题）
   - 迷宫、岛屿（网格DFS）

4. **学会剪枝优化**
   - 可行性剪枝：不合法直接跳过
   - 最优性剪枝：不可能更优就放弃
   - 记忆化：避免重复计算

5. **注意细节**
   - 一定要回溯（撤销选择）
   - visited标记要恢复
   - 避免产生重复结果

---

**重要提醒：** 本课只讲基于数组的DFS，树和图的DFS将在第三阶段学习！

**下节课预告：** 第25课将学习广度优先搜索（BFS），掌握层序遍历和最短路径问题的解法。
