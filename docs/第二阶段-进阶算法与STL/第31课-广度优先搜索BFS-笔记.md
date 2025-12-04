# 第31课：广度优先搜索（BFS）- 课程笔记

## 一、核心概念

### 1.1 什么是广度优先搜索（BFS）

**定义：** 广度优先搜索（Breadth-First Search, BFS）是一种图遍历算法，从起点开始，先访问所有距离为1的节点，再访问所有距离为2的节点，逐层扩展，直到找到目标或遍历完所有节点。

**形象比喻：**
- 就像水波纹从中心向外扩散，一圈一圈地扩展
- 类似于向池塘投入一颗石子，水波一层层向外扩散

**核心思想：**
1. 从起点开始搜索
2. 先访问离起点最近的节点
3. 再访问次近的节点
4. 一层一层向外扩展

### 1.2 BFS的实现方式

BFS使用**队列（queue）**实现：
- 先进先出（FIFO）的特性保证了按层序遍历
- 每次从队首取出节点进行处理
- 将未访问的相邻节点加入队尾

**基本流程：**
```
1. 将起点加入队列
2. 标记起点为已访问
3. 当队列不为空时：
   a. 取出队首节点
   b. 处理该节点
   c. 将该节点所有未访问的相邻节点加入队列
   d. 标记这些节点为已访问
```

### 1.3 BFS的特点

| 特点 | 说明 | 详细解释 |
|------|------|---------|
| 实现方式 | 队列（queue） | 使用先进先出的队列结构 |
| 空间复杂度 | O(w) | w为搜索树的最大宽度 |
| 时间复杂度 | O(V+E) | V为节点数，E为边数 |
| 完备性 | 完备 | 只要解存在，一定能找到 |
| 最优性 | 保证最短路径 | 在无权图或等权图中保证找到最短路径 |
| 适用场景 | 最短路径、层序遍历 | 求最短步数、最少次数等问题 |

### 1.4 BFS基本模板

```cpp
#include <iostream>
#include <queue>
#include <cstring>
using namespace std;

const int MAXN = 1005;
bool visited[MAXN];

void bfs(int start) {
    queue<int> q;
    memset(visited, false, sizeof(visited));

    // 初始化：起点入队
    q.push(start);
    visited[start] = true;

    // BFS主循环
    while (!q.empty()) {
        int u = q.front();
        q.pop();

        // 处理当前节点
        cout << "访问节点: " << u << endl;

        // 遍历相邻节点（具体实现根据问题而定）
        // for (int v : 相邻节点) {
        //     if (!visited[v]) {
        //         visited[v] = true;
        //         q.push(v);
        //     }
        // }
    }
}
```

---

## 二、关键代码示例

### 2.1 一维数组的BFS

**问题描述：** 在一个长度为n的一维数组中，每次可以向前或向后移动k步，求从起点start到终点end的最少移动步数。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <cstring>
using namespace std;

const int MAXN = 100005;
int dist[MAXN];        // 记录到达每个位置的最短距离
bool visited[MAXN];    // 标记是否访问过

int bfs(int start, int end, int k, int n) {
    queue<int> q;
    memset(visited, false, sizeof(visited));
    memset(dist, -1, sizeof(dist));

    // 初始化起点
    q.push(start);
    visited[start] = true;
    dist[start] = 0;

    while (!q.empty()) {
        int pos = q.front();
        q.pop();

        // 到达终点
        if (pos == end) {
            return dist[pos];
        }

        // 向前移动k步
        int next1 = pos + k;
        if (next1 < n && !visited[next1]) {
            visited[next1] = true;
            dist[next1] = dist[pos] + 1;
            q.push(next1);
        }

        // 向后移动k步
        int next2 = pos - k;
        if (next2 >= 0 && !visited[next2]) {
            visited[next2] = true;
            dist[next2] = dist[pos] + 1;
            q.push(next2);
        }
    }

    return -1;  // 无法到达
}

int main() {
    int n = 10, start = 0, end = 9, k = 3;
    int steps = bfs(start, end, k, n);

    if (steps == -1) {
        cout << "无法到达终点" << endl;
    } else {
        cout << "最少步数：" << steps << endl;
    }

    return 0;
}
```

**关键点：**
- 使用dist数组记录每个位置的最短距离
- 使用visited数组避免重复访问
- 每次扩展两个方向（前进k步和后退k步）

### 2.2 迷宫最短路径（二维数组BFS）

**问题描述：** 给定一个迷宫，'#'表示墙，'.'表示通路，求从起点(sx, sy)到终点(ex, ey)的最短路径长度。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <cstring>
using namespace std;

const int MAXN = 105;
char maze[MAXN][MAXN];
int dist[MAXN][MAXN];
int n, m;

// 四个方向：上、右、下、左
int dx[] = {-1, 0, 1, 0};
int dy[] = {0, 1, 0, -1};

int bfs(int sx, int sy, int ex, int ey) {
    queue<pair<int, int>> q;

    // 初始化距离数组
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            dist[i][j] = -1;
        }
    }

    // 起点入队
    q.push({sx, sy});
    dist[sx][sy] = 0;

    while (!q.empty()) {
        auto [x, y] = q.front();
        q.pop();

        // 到达终点
        if (x == ex && y == ey) {
            return dist[x][y];
        }

        // 尝试四个方向
        for (int i = 0; i < 4; i++) {
            int nx = x + dx[i];
            int ny = y + dy[i];

            // 检查边界和可行性
            if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                maze[nx][ny] != '#' && dist[nx][ny] == -1) {

                dist[nx][ny] = dist[x][y] + 1;
                q.push({nx, ny});
            }
        }
    }

    return -1;  // 无法到达
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> maze[i][j];
        }
    }

    int sx, sy, ex, ey;
    cin >> sx >> sy >> ex >> ey;

    int result = bfs(sx, sy, ex, ey);

    if (result == -1) {
        cout << "无法到达终点" << endl;
    } else {
        cout << "最短路径长度：" << result << endl;
    }

    return 0;
}
```

**关键点：**
- 使用方向数组dx[]和dy[]简化代码
- dist[i][j] = -1表示未访问，其他值表示从起点到(i,j)的最短距离
- BFS保证第一次到达某个位置时就是最短路径

### 2.3 分层BFS（逐层处理）

**问题描述：** 有些问题需要明确知道当前在哪一层，或者需要对每一层进行特殊处理。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
using namespace std;

int bfsLayerByLayer(int start, int end, int k, int n) {
    queue<int> q;
    bool visited[MAXN] = {false};

    q.push(start);
    visited[start] = true;
    int level = 0;

    while (!q.empty()) {
        int size = q.size();  // 当前层的元素数量

        cout << "第 " << level << " 层: ";

        // 处理当前层的所有元素
        for (int i = 0; i < size; i++) {
            int pos = q.front();
            q.pop();

            cout << pos << " ";

            if (pos == end) {
                cout << "\n到达终点！" << endl;
                return level;
            }

            // 扩展到下一层
            int next1 = pos + k;
            if (next1 < n && !visited[next1]) {
                visited[next1] = true;
                q.push(next1);
            }

            int next2 = pos - k;
            if (next2 >= 0 && !visited[next2]) {
                visited[next2] = true;
                q.push(next2);
            }
        }

        cout << endl;
        level++;
    }

    return -1;
}
```

**关键技巧：**
- 在while循环开始时记录`int size = q.size()`
- 用for循环处理当前层的所有节点
- 这样可以准确知道每个节点在第几层

### 2.4 泛洪算法（Flood Fill）

**问题描述：** 给定一个二维图像数组和起始坐标，将起始位置及其所有连通的相同颜色区域改为新颜色。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

void floodFillBFS(int x, int y, int oldColor, int newColor,
                   vector<vector<int>>& image) {
    int n = image.size(), m = image[0].size();

    // 新旧颜色相同，无需填充
    if (image[x][y] != oldColor || oldColor == newColor) return;

    queue<pair<int, int>> q;
    q.push({x, y});
    image[x][y] = newColor;

    int dx[] = {-1, 0, 1, 0};
    int dy[] = {0, 1, 0, -1};

    while (!q.empty()) {
        auto [cx, cy] = q.front();
        q.pop();

        // 尝试四个方向
        for (int i = 0; i < 4; i++) {
            int nx = cx + dx[i];
            int ny = cy + dy[i];

            if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                image[nx][ny] == oldColor) {

                image[nx][ny] = newColor;
                q.push({nx, ny});
            }
        }
    }
}

int main() {
    vector<vector<int>> image = {
        {1, 1, 1},
        {1, 1, 0},
        {1, 0, 1}
    };

    cout << "原始图像：" << endl;
    for (auto& row : image) {
        for (int val : row) {
            cout << val << " ";
        }
        cout << endl;
    }

    floodFillBFS(1, 1, 1, 2, image);

    cout << "\n填充后图像：" << endl;
    for (auto& row : image) {
        for (int val : row) {
            cout << val << " ";
        }
        cout << endl;
    }

    return 0;
}
```

**应用场景：**
- 图像处理中的"油漆桶"工具
- 扫雷游戏中点击空白区域的自动展开
- 计算岛屿数量
- 区域染色问题

---

## 三、常见错误

### 错误1：忘记标记已访问

**错误代码：**
```cpp
void bfs(int start) {
    queue<int> q;
    q.push(start);
    // 忘记标记起点为已访问

    while (!q.empty()) {
        int u = q.front();
        q.pop();

        for (int v : neighbors(u)) {
            // 忘记检查是否已访问
            q.push(v);  // 可能导致死循环！
        }
    }
}
```

**正确做法：**
- 节点入队时立即标记为已访问
- 在添加相邻节点前检查是否已访问

### 错误2：标记时机错误

**错误代码：**
```cpp
while (!q.empty()) {
    int u = q.front();
    q.pop();
    visited[u] = true;  // 错误：出队时才标记

    for (int v : neighbors(u)) {
        if (!visited[v]) {
            q.push(v);  // 同一个节点可能被多次入队
        }
    }
}
```

**正确做法：**
```cpp
while (!q.empty()) {
    int u = q.front();
    q.pop();

    for (int v : neighbors(u)) {
        if (!visited[v]) {
            visited[v] = true;  // 正确：入队时立即标记
            q.push(v);
        }
    }
}
```

### 错误3：边界检查不完整

**错误代码：**
```cpp
int nx = x + dx[i];
int ny = y + dy[i];
if (maze[nx][ny] != '#') {  // 没有检查边界！
    q.push({nx, ny});
}
```

**正确做法：**
```cpp
int nx = x + dx[i];
int ny = y + dy[i];
if (nx >= 0 && nx < n && ny >= 0 && ny < m &&  // 先检查边界
    maze[nx][ny] != '#') {
    q.push({nx, ny});
}
```

### 错误4：分层BFS时size变化

**错误代码：**
```cpp
while (!q.empty()) {
    for (int i = 0; i < q.size(); i++) {  // 错误：q.size()会动态变化
        int u = q.front();
        q.pop();
        // 添加新节点到队列，导致size变化
        q.push(v);
    }
}
```

**正确做法：**
```cpp
while (!q.empty()) {
    int size = q.size();  // 先保存当前层的大小
    for (int i = 0; i < size; i++) {
        int u = q.front();
        q.pop();
        // 添加新节点到队列
        q.push(v);
    }
}
```

### 错误5：使用DFS而非BFS

**问题：** 某些最短路径问题使用DFS会超时或得到错误结果。

**错误思路：** 用DFS遍历所有路径，找最短的一条
- 时间复杂度高
- 不能保证先找到的就是最短路径

**正确思路：** 使用BFS
- 保证第一次到达目标时就是最短路径
- 不需要遍历所有路径

---

## 四、示例程序

### 示例1：岛屿数量（LeetCode 200）

**问题描述：** 给定一个由'1'（陆地）和'0'（水域）组成的二维网格，计算岛屿的数量。岛屿被水包围，由相邻的陆地水平或垂直连接而成。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int numIslands(vector<vector<char>>& grid) {
    int n = grid.size();
    if (n == 0) return 0;
    int m = grid[0].size();

    int count = 0;
    int dx[] = {-1, 0, 1, 0};
    int dy[] = {0, 1, 0, -1};

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == '1') {
                // 发现一个新岛屿
                count++;

                // 使用BFS将整个岛屿标记为已访问
                queue<pair<int, int>> q;
                q.push({i, j});
                grid[i][j] = '0';  // 标记为已访问

                while (!q.empty()) {
                    auto [x, y] = q.front();
                    q.pop();

                    for (int d = 0; d < 4; d++) {
                        int nx = x + dx[d];
                        int ny = y + dy[d];

                        if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                            grid[nx][ny] == '1') {

                            grid[nx][ny] = '0';
                            q.push({nx, ny});
                        }
                    }
                }
            }
        }
    }

    return count;
}

int main() {
    vector<vector<char>> grid = {
        {'1', '1', '0', '0', '0'},
        {'1', '1', '0', '0', '0'},
        {'0', '0', '1', '0', '0'},
        {'0', '0', '0', '1', '1'}
    };

    cout << "岛屿数量：" << numIslands(grid) << endl;
    return 0;
}
```

### 示例2：腐烂的橘子（LeetCode 994）

**问题描述：** 在网格中，值为0表示空单元格，值为1表示新鲜橘子，值为2表示腐烂的橘子。每分钟，腐烂的橘子会使其四周的新鲜橘子腐烂。求所有橘子腐烂所需的最少时间。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int orangesRotting(vector<vector<int>>& grid) {
    int n = grid.size(), m = grid[0].size();
    queue<pair<int, int>> q;
    int fresh = 0;

    // 统计新鲜橘子数量，将腐烂橘子入队
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == 2) {
                q.push({i, j});
            } else if (grid[i][j] == 1) {
                fresh++;
            }
        }
    }

    // 没有新鲜橘子
    if (fresh == 0) return 0;

    int dx[] = {-1, 0, 1, 0};
    int dy[] = {0, 1, 0, -1};
    int minutes = 0;

    while (!q.empty()) {
        int size = q.size();
        bool hasRotten = false;

        // 处理当前分钟的所有腐烂橘子
        for (int i = 0; i < size; i++) {
            auto [x, y] = q.front();
            q.pop();

            for (int d = 0; d < 4; d++) {
                int nx = x + dx[d];
                int ny = y + dy[d];

                if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                    grid[nx][ny] == 1) {

                    grid[nx][ny] = 2;
                    fresh--;
                    q.push({nx, ny});
                    hasRotten = true;
                }
            }
        }

        if (hasRotten) minutes++;
    }

    return fresh == 0 ? minutes : -1;
}

int main() {
    vector<vector<int>> grid = {
        {2, 1, 1},
        {1, 1, 0},
        {0, 1, 1}
    };

    int result = orangesRotting(grid);

    if (result == -1) {
        cout << "无法让所有橘子腐烂" << endl;
    } else {
        cout << "所有橘子腐烂需要 " << result << " 分钟" << endl;
    }

    return 0;
}
```

### 示例3：被围绕的区域（LeetCode 130）

**问题描述：** 给定一个二维网格，将所有被'X'包围的'O'区域捕获并填充为'X'。注意：边界上的'O'不会被捕获。

**思路：** 反向思考，从边界的'O'开始BFS，标记所有与边界连通的'O'，剩余的'O'就是被包围的。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

void solve(vector<vector<char>>& board) {
    int n = board.size();
    if (n == 0) return;
    int m = board[0].size();

    queue<pair<int, int>> q;

    // 将边界上的'O'及其连通区域标记为'B'
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if ((i == 0 || i == n-1 || j == 0 || j == m-1) &&
                board[i][j] == 'O') {
                q.push({i, j});
                board[i][j] = 'B';
            }
        }
    }

    int dx[] = {-1, 0, 1, 0};
    int dy[] = {0, 1, 0, -1};

    // BFS标记所有与边界连通的'O'
    while (!q.empty()) {
        auto [x, y] = q.front();
        q.pop();

        for (int i = 0; i < 4; i++) {
            int nx = x + dx[i];
            int ny = y + dy[i];

            if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                board[nx][ny] == 'O') {

                board[nx][ny] = 'B';
                q.push({nx, ny});
            }
        }
    }

    // 转换：'O' -> 'X'（被包围的），'B' -> 'O'（不被包围的）
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (board[i][j] == 'O') {
                board[i][j] = 'X';
            } else if (board[i][j] == 'B') {
                board[i][j] = 'O';
            }
        }
    }
}

int main() {
    vector<vector<char>> board = {
        {'X', 'X', 'X', 'X'},
        {'X', 'O', 'O', 'X'},
        {'X', 'X', 'O', 'X'},
        {'X', 'O', 'X', 'X'}
    };

    cout << "原始棋盘：" << endl;
    for (auto& row : board) {
        for (char c : row) {
            cout << c << " ";
        }
        cout << endl;
    }

    solve(board);

    cout << "\n处理后棋盘：" << endl;
    for (auto& row : board) {
        for (char c : row) {
            cout << c << " ";
        }
        cout << endl;
    }

    return 0;
}
```

### 示例4：打开转盘锁

**问题描述：** 有一个4位数字的转盘锁，初始为"0000"。每次可以将其中一个数字向上或向下转动一位。给定一些死亡数字（不能转到这些数字），求从"0000"转到目标数字的最少次数。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <unordered_set>
#include <vector>
#include <string>
using namespace std;

int openLock(vector<string>& deadends, string target) {
    unordered_set<string> dead(deadends.begin(), deadends.end());
    unordered_set<string> visited;

    if (dead.count("0000")) return -1;
    if (target == "0000") return 0;

    queue<pair<string, int>> q;
    q.push({"0000", 0});
    visited.insert("0000");

    while (!q.empty()) {
        auto [cur, step] = q.front();
        q.pop();

        if (cur == target) return step;

        // 8种转动方式（4个位置，每个位置+1或-1）
        for (int i = 0; i < 4; i++) {
            for (int d = -1; d <= 1; d += 2) {
                string next = cur;
                next[i] = ((next[i] - '0' + d + 10) % 10) + '0';

                if (!visited.count(next) && !dead.count(next)) {
                    visited.insert(next);
                    q.push({next, step + 1});
                }
            }
        }
    }

    return -1;
}

int main() {
    vector<string> deadends = {"0201", "0101", "0102", "1212", "2002"};
    string target = "0202";

    int result = openLock(deadends, target);

    if (result == -1) {
        cout << "无法打开锁" << endl;
    } else {
        cout << "最少需要 " << result << " 步" << endl;
    }

    return 0;
}
```

### 示例5：双向BFS优化

**问题描述：** 对于某些问题，如果起点和终点都已知，可以使用双向BFS优化。

**代码实现：**
```cpp
#include <iostream>
#include <queue>
#include <unordered_set>
using namespace std;

int bidirectionalBFS(int start, int end, int k, int n) {
    if (start == end) return 0;

    unordered_set<int> visited1, visited2;
    queue<int> q1, q2;

    q1.push(start);
    q2.push(end);
    visited1.insert(start);
    visited2.insert(end);

    int step = 0;

    while (!q1.empty() && !q2.empty()) {
        // 优化：总是扩展较小的队列
        if (q1.size() > q2.size()) {
            swap(q1, q2);
            swap(visited1, visited2);
        }

        int size = q1.size();
        step++;

        for (int i = 0; i < size; i++) {
            int cur = q1.front();
            q1.pop();

            // 尝试前进和后退
            int moves[] = {cur + k, cur - k};
            for (int next : moves) {
                if (next < 0 || next >= n) continue;

                // 相遇
                if (visited2.count(next)) {
                    return step;
                }

                if (!visited1.count(next)) {
                    visited1.insert(next);
                    q1.push(next);
                }
            }
        }
    }

    return -1;
}

int main() {
    int n = 100, start = 0, end = 97, k = 7;
    int result = bidirectionalBFS(start, end, k, n);

    cout << "双向BFS最少步数：" << result << endl;

    return 0;
}
```

---

## 五、课后作业

### 必做题

1. **P1443：马的遍历**
   - 题目链接：https://www.luogu.com.cn/problem/P1443
   - 难度：普及/提高-
   - 知识点：BFS、棋盘问题
   - 说明：经典的马走日字问题，求马到达棋盘每个位置的最少步数

2. **P1162：填涂颜色**
   - 题目链接：https://www.luogu.com.cn/problem/P1162
   - 难度：普及+
   - 知识点：BFS、泛洪算法
   - 说明：判断封闭区域并填充颜色

3. **P1747：好奇怪的游戏**
   - 题目链接：https://www.luogu.com.cn/problem/P1747
   - 难度：普及/提高-
   - 知识点：BFS、多种移动方式
   - 说明：同时支持马和象的移动，求最短路径

### 选做题

1. **P1135：奇怪的电梯**
   - 题目链接：https://www.luogu.com.cn/problem/P1135
   - 难度：普及/提高-
   - 知识点：BFS、一维数组
   - 说明：每层电梯只能上升或下降固定层数

2. **P1032：字串变换**
   - 题目链接：https://www.luogu.com.cn/problem/P1032
   - 难度：提高+
   - 知识点：BFS、字符串、状态搜索
   - 说明：使用给定的变换规则，求从起始字符串到目标字符串的最少步数

3. **P1126：机器人搬重物**
   - 题目链接：https://www.luogu.com.cn/problem/P1126
   - 难度：普及+
   - 知识点：BFS、方向状态
   - 说明：机器人需要考虑方向和占用空间

### 挑战题

1. **P2895：[USACO08FEB]Meteor Shower S**
   - 题目链接：https://www.luogu.com.cn/problem/P2895
   - 难度：普及+/提高
   - 知识点：BFS、时间维度
   - 说明：流星雨问题，需要考虑时间因素

2. **P3956：[NOIP2017 普及组] 棋盘**
   - 题目链接：https://www.luogu.com.cn/problem/P3956
   - 难度：普及+
   - 知识点：BFS、多维状态
   - 说明：带颜色的棋盘问题，需要记录更多状态信息

3. **P4017：最大食物链计数**
   - 题目链接：https://www.luogu.com.cn/problem/P4017
   - 难度：普及+/提高
   - 知识点：BFS、动态规划、拓扑排序
   - 说明：综合性问题，可以用BFS配合其他算法解决

---

## 六、重点记忆

### 6.1 BFS vs DFS 对比表

| 对比项 | BFS（广度优先） | DFS（深度优先） |
|--------|----------------|----------------|
| 数据结构 | 队列（queue） | 栈（stack）或递归 |
| 遍历顺序 | 一层一层向外扩展 | 一条路走到底再回溯 |
| 空间复杂度 | O(w)，w为最大宽度 | O(h)，h为最大深度 |
| 最短路径 | 能保证（无权图） | 不能保证 |
| 实现难度 | 需要队列 | 递归实现简单 |
| 适用场景 | 最短路径、层序遍历 | 全排列、组合、路径搜索 |
| 典型问题 | 迷宫最短路、最少步数 | N皇后、全排列、连通性 |

### 6.2 BFS应用场景总结

| 问题类型 | 特征 | 典型例题 |
|---------|------|----------|
| 最短路径 | 求从起点到终点的最短路径或最少步数 | 迷宫问题、马的遍历 |
| 层序遍历 | 需要分层处理或记录层数 | 腐烂的橘子 |
| 泛洪填充 | 填充连通区域、计算连通块数量 | 岛屿数量、图像渲染 |
| 状态搜索 | 状态空间搜索，求最少转换次数 | 打开转盘锁、单词接龙 |
| 多源BFS | 多个起点同时扩散 | 腐烂的橘子、01矩阵 |

### 6.3 BFS实现要点

| 要点 | 说明 | 代码示例 |
|------|------|----------|
| 访问标记 | 入队时立即标记，防止重复访问 | `visited[v] = true; q.push(v);` |
| 队列操作 | 先front()取值，再pop()弹出 | `int u = q.front(); q.pop();` |
| 边界检查 | 先检查边界再访问数组 | `if (nx >= 0 && nx < n && ...)` |
| 距离记录 | 使用dist数组记录最短距离 | `dist[v] = dist[u] + 1;` |
| 分层处理 | 提前保存队列大小 | `int size = q.size();` |

### 6.4 常用方向数组

```cpp
// 四方向（上右下左）
int dx[] = {-1, 0, 1, 0};
int dy[] = {0, 1, 0, -1};

// 八方向（包括对角线）
int dx[] = {-1, -1, -1, 0, 0, 1, 1, 1};
int dy[] = {-1, 0, 1, -1, 1, -1, 0, 1};

// 马走日（国际象棋骑士）
int dx[] = {-2, -1, 1, 2, 2, 1, -1, -2};
int dy[] = {1, 2, 2, 1, -1, -2, -2, -1};
```

### 6.5 时间复杂度分析

| 场景 | 时间复杂度 | 说明 |
|------|-----------|------|
| 一维数组BFS | O(n) | n为数组长度 |
| 二维数组BFS | O(n×m) | n×m为网格大小 |
| 状态空间BFS | O(状态数×转移数) | 取决于状态空间大小 |
| 双向BFS | O(b^(d/2)) | b为分支因子，d为深度 |

---

## 七、课后思考题

1. **为什么BFS能保证找到最短路径？**
   - 提示：思考BFS的扩展顺序

2. **什么时候用BFS，什么时候用DFS？**
   - 提示：考虑问题的目标和数据规模

3. **双向BFS为什么更高效？**
   - 提示：比较搜索树的大小

4. **如何在BFS中记录完整路径？**
   - 提示：可以记录父节点信息

5. **泛洪算法的BFS和DFS实现有何区别？**
   - 提示：考虑栈溢出和内存使用

---

## 八、学习建议

1. **掌握基本模板**
   - 熟练掌握BFS的标准写法
   - 理解队列的作用
   - 掌握visited数组的使用

2. **理解核心思想**
   - BFS是逐层扩展的
   - 第一次到达即为最短
   - 适合求最短路径问题

3. **多做练习**
   - 从简单的一维数组开始
   - 逐步过渡到二维网格
   - 最后挑战状态空间搜索

4. **对比学习**
   - 对比BFS和DFS的异同
   - 理解各自的适用场景
   - 学会选择合适的算法

5. **注意细节**
   - 边界检查要完整
   - 标记时机要正确
   - 分层处理要准确

---

**下节预告：** 第32课将学习贪心算法，掌握贪心策略的设计和证明方法。
