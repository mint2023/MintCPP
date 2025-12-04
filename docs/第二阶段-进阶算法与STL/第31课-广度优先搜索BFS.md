# 第30课：广度优先搜索（BFS）

## 课程信息
- 课时：2课时
- 难度：中等
- 类型：搜索算法
- 目标：掌握BFS的实现和最短路应用

## 教学目标
1. 理解广度优先搜索的概念
2. 掌握BFS的队列实现
3. 理解层序遍历的思想
4. 掌握最短路径的BFS解法
5. 了解双向BFS优化
6. 能够区分BFS和DFS的适用场景

## 知识点清单
- BFS基本概念
- 队列实现BFS
- 层序遍历
- 最短路径问题
- 状态转移
- 双向BFS
- BFS优化技巧

---

## 一、BFS基本概念

### 1.1 什么是BFS

**广度优先搜索（Breadth-First Search, BFS）**：
- 从起点开始，先访问所有距离为1的节点
- 再访问所有距离为2的节点
- 逐层扩展，直到找到目标或遍历完所有节点

**类比：** 水波纹从中心向外扩散，一圈一圈地扩展。

### 1.2 BFS的特点

| 特点 | 说明 |
|------|------|
| 实现方式 | 队列 |
| 空间复杂度 | O(w)，w为最大宽度 |
| 完备性 | 完备 |
| 最优性 | 保证最短路径（无权图） |
| 适用场景 | 最短路径、层序遍历 |

### 1.3 BFS基本模板

```cpp
#include <queue>
using namespace std;

void bfs(int start) {
    queue<int> q;
    bool visited[MAXN] = {false};

    // 初始化
    q.push(start);
    visited[start] = true;

    // BFS主循环
    while (!q.empty()) {
        int u = q.front();
        q.pop();

        // 处理当前节点
        process(u);

        // 遍历相邻节点
        for (int v : neighbors(u)) {
            if (!visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }
}
```

---

## 二、基于数组的BFS

### 2.1 一维数组的BFS

**问题**：在一维数组中，每次可以向前或向后移动k步，求从起点到终点的最少步数。

```cpp
#include <iostream>
#include <queue>
#include <cstring>
using namespace std;

const int MAXN = 100005;
int dist[MAXN];
bool visited[MAXN];

int bfs(int start, int end, int k, int n) {
    queue<int> q;
    memset(visited, false, sizeof(visited));
    memset(dist, -1, sizeof(dist));

    q.push(start);
    visited[start] = true;
    dist[start] = 0;

    while (!q.empty()) {
        int pos = q.front();
        q.pop();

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
    cout << "最少步数：" << steps << endl;
    return 0;
}
```

### 2.2 分层BFS（记录层数）

```cpp
void bfsWithLevel(int start, int end) {
    queue<pair<int, int>> q;  // {位置, 层数}
    bool visited[MAXN] = {false};

    q.push({start, 0});
    visited[start] = true;

    while (!q.empty()) {
        auto [pos, level] = q.front();
        q.pop();

        cout << "位置 " << pos << " 在第 " << level << " 层" << endl;

        if (pos == end) {
            cout << "到达终点，共" << level << "步" << endl;
            return;
        }

        // 扩展下一层
        // ...（根据具体问题定义）
    }
}
```

### 2.3 逐层处理的BFS

```cpp
int bfsLayerByLayer(int start, int end) {
    queue<int> q;
    bool visited[MAXN] = {false};

    q.push(start);
    visited[start] = true;
    int level = 0;

    while (!q.empty()) {
        int size = q.size();  // 当前层的元素数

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
            // ...（根据具体问题定义）
        }

        cout << endl;
        level++;
    }

    return -1;
}
```

---

## 三、迷宫最短路径

### 3.1 基本BFS求最短路

```cpp
#include <queue>
using namespace std;

const int MAXN = 105;
char maze[MAXN][MAXN];
int dist[MAXN][MAXN];  // 距离
int n, m;

int dx[] = {-1, 0, 1, 0};
int dy[] = {0, 1, 0, -1};

int bfs(int sx, int sy, int ex, int ey) {
    queue<pair<int, int>> q;

    // 初始化距离
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            dist[i][j] = -1;
        }
    }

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

            if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                maze[nx][ny] != '#' && dist[nx][ny] == -1) {

                dist[nx][ny] = dist[x][y] + 1;
                q.push({nx, ny});
            }
        }
    }

    return -1;  // 无法到达
}
```

### 3.2 记录路径的BFS

```cpp
struct Node {
    int x, y;
    int parent;  // 父节点在队列中的索引
};

vector<Node> nodes;

vector<pair<int, int>> bfsPath(int sx, int sy, int ex, int ey) {
    queue<int> q;  // 队列存储节点索引
    bool visited[MAXN][MAXN] = {false};

    nodes.clear();
    nodes.push_back({sx, sy, -1});
    q.push(0);
    visited[sx][sy] = true;

    int endIndex = -1;

    while (!q.empty()) {
        int idx = q.front();
        q.pop();

        int x = nodes[idx].x;
        int y = nodes[idx].y;

        if (x == ex && y == ey) {
            endIndex = idx;
            break;
        }

        for (int i = 0; i < 4; i++) {
            int nx = x + dx[i];
            int ny = y + dy[i];

            if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                maze[nx][ny] != '#' && !visited[nx][ny]) {

                visited[nx][ny] = true;
                nodes.push_back({nx, ny, idx});
                q.push(nodes.size() - 1);
            }
        }
    }

    // 回溯路径
    vector<pair<int, int>> path;
    int idx = endIndex;
    while (idx != -1) {
        path.push_back({nodes[idx].x, nodes[idx].y});
        idx = nodes[idx].parent;
    }

    reverse(path.begin(), path.end());
    return path;
}
```

---

## 四、状态空间搜索

### 4.1 基本状态BFS

```cpp
struct State {
    int x, y, step;
    // 可以添加其他状态信息
};

int bfsState(State start, State end) {
    queue<State> q;
    set<pair<int, int>> visited;

    q.push(start);
    visited.insert({start.x, start.y});

    while (!q.empty()) {
        State cur = q.front();
        q.pop();

        if (cur.x == end.x && cur.y == end.y) {
            return cur.step;
        }

        // 状态转移
        for (每个可能的转移) {
            State next = getNextState(cur);

            if (isValid(next) && !visited.count({next.x, next.y})) {
                visited.insert({next.x, next.y});
                q.push(next);
            }
        }
    }

    return -1;
}
```

### 4.2 例题：打开转盘锁

**问题：** 4位密码锁，每次可以转动一个位，求从"0000"到目标的最少步数。

```cpp
int openLock(vector<string>& deadends, string target) {
    unordered_set<string> dead(deadends.begin(), deadends.end());
    unordered_set<string> visited;

    if (dead.count("0000")) return -1;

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
```

---

## 五、泛洪算法（Flood Fill）

### 5.1 什么是泛洪算法

**泛洪算法（Flood Fill）**：也称为填充算法、种子填充，是一种从起点开始，向所有与起点连通的区域扩散的算法。

**经典应用：**
- 图像处理软件中的"油漆桶"工具
- 扫雷游戏中点击空白区域的自动展开
- 计算连通块数量（如岛屿数量问题）
- 区域染色问题

**类比：** 就像在一张纸上滴一滴墨水，墨水会沿着纸的纤维向四周扩散，直到填满整个连通区域。

### 5.2 泛洪算法的两种实现

#### 方法1：DFS递归实现

```cpp
void floodFillDFS(int x, int y, int oldColor, int newColor, vector<vector<int>>& image) {
    int n = image.size(), m = image[0].size();

    // 边界检查
    if (x < 0 || x >= n || y < 0 || y >= m) return;

    // 颜色不匹配或已染色
    if (image[x][y] != oldColor || image[x][y] == newColor) return;

    // 染色
    image[x][y] = newColor;

    // 向四个方向递归
    floodFillDFS(x - 1, y, oldColor, newColor, image);  // 上
    floodFillDFS(x + 1, y, oldColor, newColor, image);  // 下
    floodFillDFS(x, y - 1, oldColor, newColor, image);  // 左
    floodFillDFS(x, y + 1, oldColor, newColor, image);  // 右
}
```

#### 方法2：BFS队列实现

```cpp
void floodFillBFS(int x, int y, int oldColor, int newColor, vector<vector<int>>& image) {
    int n = image.size(), m = image[0].size();

    if (image[x][y] != oldColor || image[x][y] == newColor) return;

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
                image[nx][ny] == oldColor && image[nx][ny] != newColor) {

                image[nx][ny] = newColor;
                q.push({nx, ny});
            }
        }
    }
}
```

### 5.3 经典应用：图像填充

**问题：** LeetCode 733 - 图像渲染

给定一个二维数组表示图像，以及起始坐标(sr, sc)和新颜色newColor，将起始像素及其所有连通的相同颜色像素改为新颜色。

```cpp
#include <vector>
#include <queue>
using namespace std;

vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int newColor) {
    int oldColor = image[sr][sc];

    // 如果新旧颜色相同，无需填充
    if (oldColor == newColor) return image;

    int n = image.size(), m = image[0].size();
    queue<pair<int, int>> q;
    q.push({sr, sc});
    image[sr][sc] = newColor;

    int dx[] = {-1, 0, 1, 0};
    int dy[] = {0, 1, 0, -1};

    while (!q.empty()) {
        auto [x, y] = q.front();
        q.pop();

        for (int i = 0; i < 4; i++) {
            int nx = x + dx[i];
            int ny = y + dy[i];

            if (nx >= 0 && nx < n && ny >= 0 && ny < m &&
                image[nx][ny] == oldColor) {

                image[nx][ny] = newColor;
                q.push({nx, ny});
            }
        }
    }

    return image;
}
```

### 5.4 经典应用：岛屿数量

**问题：** LeetCode 200 - 岛屿数量

给定一个二维网格，'1'表示陆地，'0'表示水域，计算岛屿的数量（岛屿被水包围，由相邻的陆地连接而成）。

```cpp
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
```

### 5.5 经典应用：被围绕的区域

**问题：** LeetCode 130 - 被围绕的区域

给定一个二维网格，将所有被'X'包围的'O'区域捕获并填充为'X'。

**思路：** 从边界的'O'开始泛洪，标记所有与边界连通的'O'，剩余的'O'就是被包围的区域。

```cpp
void solve(vector<vector<char>>& board) {
    int n = board.size();
    if (n == 0) return;
    int m = board[0].size();

    queue<pair<int, int>> q;

    // 将边界上的'O'及其连通区域标记为'B'
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if ((i == 0 || i == n-1 || j == 0 || j == m-1) && board[i][j] == 'O') {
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

    // 转换：'O' -> 'X', 'B' -> 'O'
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
```

### 5.6 四连通 vs 八连通

**四连通：** 只能向上、下、左、右四个方向扩散

```cpp
int dx[] = {-1, 0, 1, 0};
int dy[] = {0, 1, 0, -1};
```

**八连通：** 可以向上下左右以及四个对角线方向扩散

```cpp
int dx[] = {-1, -1, -1, 0, 0, 1, 1, 1};
int dy[] = {-1, 0, 1, -1, 1, -1, 0, 1};
```

---

## 六、双向BFS

### 6.1 双向BFS原理

从起点和终点同时开始BFS，当两个搜索相遇时即找到最短路径。

**优势：** 时间复杂度从O(b^d)降低到O(b^(d/2))

### 6.2 双向BFS实现

```cpp
int bidirectionalBFS(int start, int end) {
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

            for (int next : getNeighbors(cur)) {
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
```

---

## 七、经典BFS问题

### 7.1 例题：腐烂的橘子

**问题：** 网格中腐烂的橘子每分钟会感染相邻的新鲜橘子，求所有橘子腐烂的最短时间。

```cpp
int orangesRotting(vector<vector<int>>& grid) {
    int n = grid.size(), m = grid[0].size();
    queue<pair<int, int>> q;
    int fresh = 0;

    // 统计新鲜橘子，将腐烂橘子入队
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == 2) {
                q.push({i, j});
            } else if (grid[i][j] == 1) {
                fresh++;
            }
        }
    }

    if (fresh == 0) return 0;

    int dx[] = {-1, 0, 1, 0};
    int dy[] = {0, 1, 0, -1};
    int minutes = 0;

    while (!q.empty()) {
        int size = q.size();
        bool hasRotten = false;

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
```

### 7.2 例题：单词接龙

```cpp
int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
    unordered_set<string> wordSet(wordList.begin(), wordList.end());
    if (!wordSet.count(endWord)) return 0;

    queue<pair<string, int>> q;
    q.push({beginWord, 1});

    while (!q.empty()) {
        auto [word, level] = q.front();
        q.pop();

        if (word == endWord) return level;

        // 尝试改变每个字符
        for (int i = 0; i < word.length(); i++) {
            string next = word;
            for (char c = 'a'; c <= 'z'; c++) {
                next[i] = c;

                if (wordSet.count(next)) {
                    q.push({next, level + 1});
                    wordSet.erase(next);  // 避免重复访问
                }
            }
        }
    }

    return 0;
}
```

---

## 八、课堂练习

### 练习1：一维数组跳跃

在一维数组中，每次可以向左或向右跳k步，求从起点到终点的最少跳跃次数。

### 练习2：迷宫最短路径

求迷宫中从起点到终点的最短路径长度。

### 练习3：岛屿数量

计算二维网格中岛屿的数量（使用BFS）。

---

## 九、作业

### 基础题
1. 迷宫最短路径问题
2. 01矩阵（LeetCode 542）- 求每个0的距离
3. 岛屿数量（LeetCode 200）- 使用BFS实现

### 进阶题
1. 腐烂的橘子（LeetCode 994）
2. 单词接龙（LeetCode 127）
3. 打开转盘锁（LeetCode 752）

### 挑战题
1. 滑动谜题（LeetCode 773）
2. 最小基因变化（LeetCode 433）
3. 跳跃游戏II（LeetCode 45）- 使用BFS解法

---

## 十、参考资源

1. LeetCode 994. 腐烂的橘子
2. LeetCode 200. 岛屿数量
3. LeetCode 127. 单词接龙
4. LeetCode 542. 01矩阵
5. 《算法竞赛进阶指南》- BFS专题

---

## 课后思考

1. BFS为什么能保证最短路径？
2. DFS和BFS如何选择？
3. 双向BFS为什么更高效？
4. 如何在BFS中记录路径？

---

**下节预告：** 第26课将学习搜索优化与剪枝，掌握提高搜索效率的各种技巧。
