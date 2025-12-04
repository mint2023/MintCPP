# 第57课：路径DP与计数DP - 学习笔记

## 核心概念

### 1. 路径DP定义

**路径DP**是指在某种限定的移动规则下，求从起点到终点的路径数量、最优路径或路径和的问题。

**关键特征：**
- 在网格、图或序列上移动
- 有明确的起点和终点
- 移动有方向限制（如只能向右、向下）
- 求解目标：路径数、最优路径、路径和

**常见问题类型：**
1. 网格路径计数
2. 带障碍物的路径
3. 数字三角形
4. 最小/最大路径和

### 2. 计数DP定义

**计数DP**是指统计满足某种条件的方案数量的动态规划问题。

**常见问题：**
- 组合数计算
- 排列数计算
- 子序列计数
- 划分方案数

---

## 一、路径DP核心模型

### 1.1 基本网格路径

**问题：** 从(0,0)到(n-1,m-1)，每次只能向右或向下，求路径数。

**状态定义：**
```
dp[i][j] = 到达位置(i,j)的路径数
```

**状态转移：**
```
dp[i][j] = dp[i-1][j] + dp[i][j-1]
```

**初始化：**
```
dp[0][j] = 1  (第一行)
dp[i][0] = 1  (第一列)
```

**完整代码：**
```cpp
#include <iostream>
using namespace std;

const int MAXN = 105;
const int MOD = 1e9 + 7;

int dp[MAXN][MAXN];

int uniquePaths(int n, int m) {
    // 初始化
    for (int i = 0; i < n; i++) dp[i][0] = 1;
    for (int j = 0; j < m; j++) dp[0][j] = 1;

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            dp[i][j] = (dp[i-1][j] + dp[i][j-1]) % MOD;
        }
    }

    return dp[n-1][m-1];
}

int main() {
    int n, m;
    cin >> n >> m;
    cout << uniquePaths(n, m) << endl;
    return 0;
}
```

**复杂度：**
- 时间：O(n×m)
- 空间：O(n×m)

### 1.2 空间优化版本

**优化思路：** dp[i][j]只依赖dp[i-1][j]和dp[i][j-1]，可以用一维数组。

```cpp
#include <iostream>
#include <vector>
using namespace std;

const int MOD = 1e9 + 7;

int uniquePaths_Optimized(int n, int m) {
    vector<int> dp(m, 1);  // 只用一行

    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            dp[j] = (dp[j] + dp[j-1]) % MOD;
        }
    }

    return dp[m-1];
}
```

**空间复杂度：** O(m)

---

## 二、带约束的路径问题

### 2.1 带障碍物的路径

**问题：** 网格中有障碍物（标记为1），只能走空地（标记为0），求路径数。

**状态转移：**
```cpp
if (grid[i][j] == 1) {
    dp[i][j] = 0;  // 障碍物，无法到达
} else {
    dp[i][j] = dp[i-1][j] + dp[i][j-1];
}
```

**完整代码：**
```cpp
#include <iostream>
#include <vector>
using namespace std;

int uniquePathsWithObstacles(vector<vector<int>>& grid) {
    int n = grid.size();
    int m = grid[0].size();

    if (grid[0][0] == 1 || grid[n-1][m-1] == 1) return 0;

    vector<vector<long long>> dp(n, vector<long long>(m, 0));
    dp[0][0] = 1;

    // 初始化第一列
    for (int i = 1; i < n; i++) {
        if (grid[i][0] == 0) dp[i][0] = dp[i-1][0];
    }

    // 初始化第一行
    for (int j = 1; j < m; j++) {
        if (grid[0][j] == 0) dp[0][j] = dp[0][j-1];
    }

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            if (grid[i][j] == 0) {
                dp[i][j] = dp[i-1][j] + dp[i][j-1];
            }
        }
    }

    return dp[n-1][m-1];
}
```

### 2.2 数字三角形

**问题：** 从顶部到底部，每次可以走到下一层相邻位置，求最大路径和。

**状态定义：**
```
dp[i][j] = 从顶部到(i,j)的最大路径和
```

**状态转移：**
```
dp[i][j] = triangle[i][j] + max(dp[i-1][j-1], dp[i-1][j])
```

**边界处理：**
- j = 0：只能从dp[i-1][0]转移
- j = i：只能从dp[i-1][i-1]转移

**完整代码：**
```cpp
#include <iostream>
#include <algorithm>
using namespace std;

const int MAXN = 1005;
int triangle[MAXN][MAXN];
int dp[MAXN][MAXN];
int n;

int maxPathSum() {
    dp[0][0] = triangle[0][0];

    for (int i = 1; i < n; i++) {
        for (int j = 0; j <= i; j++) {
            dp[i][j] = triangle[i][j];

            if (j == 0) {
                dp[i][j] += dp[i-1][0];
            } else if (j == i) {
                dp[i][j] += dp[i-1][i-1];
            } else {
                dp[i][j] += max(dp[i-1][j-1], dp[i-1][j]);
            }
        }
    }

    int maxSum = dp[n-1][0];
    for (int j = 1; j < n; j++) {
        maxSum = max(maxSum, dp[n-1][j]);
    }

    return maxSum;
}
```

### 2.3 最小路径和

**问题：** 网格中每个格子有数字，求从左上到右下的最小路径和。

**状态转移：**
```
dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])
```

**代码：**
```cpp
int minPathSum(vector<vector<int>>& grid) {
    int n = grid.size();
    int m = grid[0].size();

    vector<vector<int>> dp(n, vector<int>(m));
    dp[0][0] = grid[0][0];

    // 初始化
    for (int j = 1; j < m; j++) dp[0][j] = dp[0][j-1] + grid[0][j];
    for (int i = 1; i < n; i++) dp[i][0] = dp[i-1][0] + grid[i][0];

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]);
        }
    }

    return dp[n-1][m-1];
}
```

---

## 三、计数DP：组合与排列

### 3.1 组合数计算（杨辉三角）

**递推公式：**
```
C(n, k) = C(n-1, k-1) + C(n-1, k)
C(n, 0) = C(n, n) = 1
```

**预处理代码：**
```cpp
const int MAXN = 1005;
const int MOD = 1e9 + 7;
long long C[MAXN][MAXN];

void precompute() {
    for (int n = 0; n < MAXN; n++) {
        C[n][0] = C[n][n] = 1;
        for (int k = 1; k < n; k++) {
            C[n][k] = (C[n-1][k-1] + C[n-1][k]) % MOD;
        }
    }
}
```

**单次计算版本：**
```cpp
long long combination(int n, int k) {
    if (k > n) return 0;
    if (k == 0 || k == n) return 1;

    // 利用C(n,k) = C(n,n-k)优化
    if (k > n - k) k = n - k;

    long long result = 1;
    for (int i = 0; i < k; i++) {
        result = result * (n - i) / (i + 1);
    }

    return result;
}
```

### 3.2 组合数取模（使用逆元）

**预处理阶乘和逆元：**
```cpp
const int MOD = 1e9 + 7;
const int MAXN = 100005;
long long fact[MAXN];  // 阶乘
long long inv[MAXN];   // 阶乘的逆元

// 快速幂求逆元
long long pow_mod(long long a, long long b, long long mod) {
    long long result = 1;
    while (b > 0) {
        if (b & 1) result = result * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return result;
}

void precompute_factorials() {
    fact[0] = 1;
    for (int i = 1; i < MAXN; i++) {
        fact[i] = fact[i-1] * i % MOD;
    }

    // 计算阶乘的逆元
    inv[MAXN-1] = pow_mod(fact[MAXN-1], MOD-2, MOD);

    for (int i = MAXN-2; i >= 0; i--) {
        inv[i] = inv[i+1] * (i+1) % MOD;
    }
}

long long C_mod(int n, int k) {
    if (k > n || k < 0) return 0;
    return fact[n] * inv[k] % MOD * inv[n-k] % MOD;
}
```

### 3.3 爬楼梯问题

**问题：** 每次可以爬1级或2级，爬n级有多少种方法？

**状态转移：**
```
dp[i] = dp[i-1] + dp[i-2]
```

**代码：**
```cpp
int climbStairs(int n) {
    if (n <= 2) return n;

    vector<long long> dp(n+1);
    dp[1] = 1;
    dp[2] = 2;

    for (int i = 3; i <= n; i++) {
        dp[i] = (dp[i-1] + dp[i-2]) % MOD;
    }

    return dp[n];
}
```

**空间优化版本：**
```cpp
int climbStairs_Optimized(int n) {
    if (n <= 2) return n;

    int prev2 = 1, prev1 = 2;

    for (int i = 3; i <= n; i++) {
        int cur = (prev1 + prev2) % MOD;
        prev2 = prev1;
        prev1 = cur;
    }

    return prev1;
}
```

### 3.4 不同子序列数量

**问题：** 字符串s的子序列中，有多少个等于字符串t？

**状态定义：**
```
dp[i][j] = s[0..i-1]的子序列中t[0..j-1]出现的次数
```

**状态转移：**
```cpp
if (s[i-1] == t[j-1]) {
    dp[i][j] = dp[i-1][j-1] + dp[i-1][j];
    // 可以选择匹配或不匹配
} else {
    dp[i][j] = dp[i-1][j];
    // 只能不选
}
```

**完整代码：**
```cpp
int numDistinct(string s, string t) {
    int n = s.length();
    int m = t.length();

    vector<vector<long long>> dp(n+1, vector<long long>(m+1, 0));

    // 空字符串是任何字符串的一个子序列
    for (int i = 0; i <= n; i++) {
        dp[i][0] = 1;
    }

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            dp[i][j] = dp[i-1][j];  // 不选s[i-1]

            if (s[i-1] == t[j-1]) {
                dp[i][j] += dp[i-1][j-1];  // 选s[i-1]
            }
        }
    }

    return dp[n][m];
}
```

---

## 四、硬币问题：组合与排列

### 4.1 硬币组合（顺序不重要）

**问题：** 组成amount的硬币组合数，[1,2]和[2,1]算同一种。

**代码：**
```cpp
int change(int amount, vector<int>& coins) {
    vector<long long> dp(amount + 1, 0);
    dp[0] = 1;

    // 先枚举物品，保证不重复计数
    for (int coin : coins) {
        for (int i = coin; i <= amount; i++) {
            dp[i] += dp[i - coin];
        }
    }

    return dp[amount];
}
```

### 4.2 硬币排列（顺序重要）

**问题：** 组成amount的硬币排列数，[1,2]和[2,1]算两种。

**代码：**
```cpp
int permutations(int amount, vector<int>& coins) {
    vector<int> dp(amount + 1, 0);
    dp[0] = 1;

    // 先枚举金额，允许不同顺序
    for (int i = 1; i <= amount; i++) {
        for (int coin : coins) {
            if (i >= coin) {
                dp[i] += dp[i - coin];
            }
        }
    }

    return dp[amount];
}
```

### 4.3 组合与排列的区别

| 类型 | 循环顺序 | 结果特点 |
|------|----------|----------|
| 组合 | 外层物品，内层容量 | 顺序不重要 |
| 排列 | 外层容量，内层物品 | 顺序重要 |

**记忆技巧：**
- **组合：** 先固定物品顺序（外层枚举物品），防止重复计数
- **排列：** 每个位置可选任何物品（外层枚举位置），允许不同顺序

---

## 五、最长上升子序列的方案数

**问题：** 求LIS的长度和方案数。

**状态设计：**
```
dp[i] = 以nums[i]结尾的LIS长度
count[i] = 以nums[i]结尾的LIS方案数
```

**状态转移：**
```cpp
for (int j = 0; j < i; j++) {
    if (nums[j] < nums[i]) {
        if (dp[j] + 1 > dp[i]) {
            // 找到更长的LIS
            dp[i] = dp[j] + 1;
            count[i] = count[j];
        } else if (dp[j] + 1 == dp[i]) {
            // 找到相同长度的LIS
            count[i] += count[j];
        }
    }
}
```

**完整代码：**
```cpp
pair<int, int> lengthOfLIS_WithCount(vector<int>& nums) {
    int n = nums.size();
    vector<int> dp(n, 1);
    vector<int> count(n, 1);

    int maxLen = 1;

    for (int i = 1; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (nums[j] < nums[i]) {
                if (dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1;
                    count[i] = count[j];
                } else if (dp[j] + 1 == dp[i]) {
                    count[i] += count[j];
                }
            }
        }
        maxLen = max(maxLen, dp[i]);
    }

    // 统计所有长度为maxLen的方案数
    int totalCount = 0;
    for (int i = 0; i < n; i++) {
        if (dp[i] == maxLen) {
            totalCount += count[i];
        }
    }

    return {maxLen, totalCount};
}
```

---

## 常见错误与注意事项

### 错误1：忘记初始化边界

**错误代码：**
```cpp
// 忘记初始化第一行和第一列
for (int i = 1; i < n; i++) {
    for (int j = 1; j < m; j++) {
        dp[i][j] = dp[i-1][j] + dp[i][j-1];
    }
}
```

**正确做法：**
```cpp
// 必须初始化
for (int i = 0; i < n; i++) dp[i][0] = 1;
for (int j = 0; j < m; j++) dp[0][j] = 1;
```

### 错误2：数据溢出

**错误代码：**
```cpp
int dp[MAXN][MAXN];  // 可能溢出
```

**正确做法：**
```cpp
long long dp[MAXN][MAXN];  // 使用long long
// 或者及时取模
dp[i][j] = (dp[i-1][j] + dp[i][j-1]) % MOD;
```

### 错误3：组合排列搞混

**组合（正确）：**
```cpp
for (int coin : coins) {
    for (int i = coin; i <= amount; i++) {
        dp[i] += dp[i - coin];
    }
}
```

**排列（正确）：**
```cpp
for (int i = 1; i <= amount; i++) {
    for (int coin : coins) {
        if (i >= coin) dp[i] += dp[i - coin];
    }
}
```

### 错误4：障碍物处理不当

**错误：**
```cpp
// 没有检查起点终点
if (grid[i][j] == 1) dp[i][j] = 0;
```

**正确：**
```cpp
// 先检查起点终点
if (grid[0][0] == 1 || grid[n-1][m-1] == 1) return 0;

// 初始化时也要考虑障碍物
for (int i = 1; i < n; i++) {
    if (grid[i][0] == 0) dp[i][0] = dp[i-1][0];
}
```

---

## 重点记忆总结表

### 路径DP模型总结

| 问题类型 | 状态定义 | 转移方程 | 初始化 |
|---------|---------|---------|--------|
| 网格路径计数 | dp[i][j]=到(i,j)路径数 | dp[i-1][j]+dp[i][j-1] | dp[0][j]=dp[i][0]=1 |
| 带障碍物路径 | dp[i][j]=到(i,j)路径数 | grid[i][j]==1?0:上式 | 考虑障碍物 |
| 数字三角形 | dp[i][j]=到(i,j)最优值 | max(dp[i-1][j-1],dp[i-1][j])+val | dp[0][0]=triangle[0][0] |
| 最小路径和 | dp[i][j]=到(i,j)最小和 | min(dp[i-1][j],dp[i][j-1])+grid | dp[0][0]=grid[0][0] |

### 计数DP模型总结

| 问题类型 | 状态定义 | 转移方程 | 特点 |
|---------|---------|---------|------|
| 组合数 | C[n][k]=C(n,k) | C[n-1][k-1]+C[n-1][k] | 杨辉三角 |
| 爬楼梯 | dp[i]=爬到i级方法数 | dp[i-1]+dp[i-2] | 斐波那契 |
| 子序列计数 | dp[i][j]=s[..i]中t[..j]个数 | 选或不选 | 二维DP |
| 硬币组合 | dp[i]=组成i的组合数 | 先物品后容量 | 完全背包 |
| 硬币排列 | dp[i]=组成i的排列数 | 先容量后物品 | 完全背包 |

### 优化技巧总结

| 优化方法 | 适用场景 | 空间复杂度 |
|---------|---------|-----------|
| 滚动数组 | 只依赖上一行 | O(m) |
| 两个变量 | 只依赖前两项 | O(1) |
| 原地修改 | 可以修改输入 | O(1) |

---

## 课后作业

### 必做题

1. **不同路径 (LeetCode 62)**
   - 题目链接：https://leetcode.cn/problems/unique-paths/
   - 难度：中等
   - 知识点：路径DP基础

2. **不同路径II (LeetCode 63)**
   - 题目链接：https://leetcode.cn/problems/unique-paths-ii/
   - 难度：中等
   - 知识点：带障碍物的路径DP

3. **三角形最小路径和 (LeetCode 120)**
   - 题目链接：https://leetcode.cn/problems/triangle/
   - 难度：中等
   - 知识点：数字三角形

4. **爬楼梯 (LeetCode 70)**
   - 题目链接：https://leetcode.cn/problems/climbing-stairs/
   - 难度：简单
   - 知识点：计数DP基础

### 进阶题

1. **不同的子序列 (LeetCode 115)**
   - 题目链接：https://leetcode.cn/problems/distinct-subsequences/
   - 难度：困难
   - 知识点：序列计数DP

2. **硬币兑换II (LeetCode 518)**
   - 题目链接：https://leetcode.cn/problems/coin-change-2/
   - 难度：中等
   - 知识点：完全背包计数

3. **组合总和IV (LeetCode 377)**
   - 题目链接：https://leetcode.cn/problems/combination-sum-iv/
   - 难度：中等
   - 知识点：排列计数

4. **最长递增子序列的个数 (LeetCode 673)**
   - 题目链接：https://leetcode.cn/problems/number-of-longest-increasing-subsequence/
   - 难度：中等
   - 知识点：LIS方案数

### 挑战题

1. **统计所有可行路径 (LeetCode 1575)**
   - 题目链接：https://leetcode.cn/problems/count-all-possible-routes/
   - 难度：困难
   - 知识点：带限制的路径计数

2. **整数拆分 (洛谷 P1466)**
   - 题目链接：https://www.luogu.com.cn/problem/P1466
   - 难度：普及/提高-
   - 知识点：整数划分

3. **最小路径和 (LeetCode 64)**
   - 题目链接：https://leetcode.cn/problems/minimum-path-sum/
   - 难度：中等
   - 知识点：网格路径和

---

## 学习建议

### 1. 路径DP学习路径

1. **基础模型**：先掌握基本网格路径
2. **添加约束**：障碍物、路径和
3. **变形问题**：数字三角形、最小路径和
4. **优化技巧**：空间优化、滚动数组

### 2. 计数DP学习路径

1. **基础计数**：爬楼梯、组合数
2. **子序列计数**：不同子序列
3. **背包计数**：硬币组合、排列
4. **复杂计数**：LIS方案数

### 3. 调试技巧

1. **打印DP表**：观察状态转移过程
2. **检查边界**：第一行、第一列、起点终点
3. **小数据测试**：3×3网格手动验证
4. **取模检查**：防止溢出

### 4. 练习建议

- 每天至少做1道路径DP题
- 每周至少做2道计数DP题
- 总结题型模板和代码框架
- 重点练习组合与排列的区别

---

## 课后思考题

1. **路径DP和其他DP有什么不同？**
   - 移动有方向限制
   - 通常在网格或序列上
   - 状态转移来自相邻位置

2. **组合数和排列数在DP中如何区分？**
   - 组合：先枚举物品，后枚举容量
   - 排列：先枚举容量，后枚举物品

3. **如何优化计数DP的空间复杂度？**
   - 滚动数组：只保留必要的一行
   - 原地修改：利用输入数组
   - 降维：从二维降为一维

4. **大数取模时如何处理除法？**
   - 使用逆元：a/b ≡ a × b^(-1) (mod p)
   - 费马小定理：b^(-1) ≡ b^(p-2) (mod p)

5. **为什么组合用"先物品后容量"，排列用"先容量后物品"？**
   - 组合：固定物品顺序，防止[1,2]和[2,1]重复
   - 排列：每个位置独立选择，允许不同顺序

---

**下节预告：** 第58课将学习DP优化技巧，包括滚动数组、单调队列优化、斜率优化等高级技巧。
