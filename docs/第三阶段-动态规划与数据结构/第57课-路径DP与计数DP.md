# 第57课:路径DP与计数DP

## 课程信息
- 课时:2课时
- 难度:中等
- 类型:动态规划
- 目标:掌握路径DP和计数DP的解题方法

## 教学目标
1. 理解路径DP的基本概念
2. 掌握网格图上的路径计数
3. 掌握带约束的路径问题
4. 理解计数DP的状态设计
5. 能够解决组合计数问题

## 知识点清单
- 路径DP基础
- 网格路径计数
- 数字三角形
- 最长上升子序列的方案数
- 组合计数问题
- 排列计数问题
- 大数取模技巧

---

## 一、路径DP基础

### 1.1 什么是路径DP

**路径DP**是指在某种限定的移动规则下,求从起点到终点的路径数量、最优路径或路径和的问题。

**常见特征:**
- 在网格、图或序列上移动
- 有明确的起点和终点
- 移动有方向限制(如只能向右、向下)
- 求路径数、最优路径或路径和

**经典问题类型:**
1. 网格路径计数
2. 带障碍物的路径
3. 数字三角形
4. 最小/最大路径和

### 1.2 基本网格路径问题

**问题描述:**
从网格的左上角(0,0)到右下角(n-1,m-1),每次只能向右或向下移动一格,求共有多少条不同的路径?

**状态定义:**
```
dp[i][j] = 到达位置(i,j)的路径数
```

**状态转移方程:**
```
dp[i][j] = dp[i-1][j] + dp[i][j-1]
```

**初始条件:**
```
dp[0][j] = 1  // 第一行,只能一直向右
dp[i][0] = 1  // 第一列,只能一直向下
```

**完整代码:**
```cpp
#include <iostream>
using namespace std;

const int MAXN = 105;
const int MOD = 1e9 + 7;

int dp[MAXN][MAXN];

int uniquePaths(int n, int m) {
    // 初始化第一行和第一列
    for (int i = 0; i < n; i++) {
        dp[i][0] = 1;
    }
    for (int j = 0; j < m; j++) {
        dp[0][j] = 1;
    }

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            dp[i][j] = dp[i-1][j] + dp[i][j-1];
            dp[i][j] %= MOD;  // 防止溢出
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

**复杂度分析:**
- 时间复杂度:O(n×m)
- 空间复杂度:O(n×m)

### 1.3 空间优化

由于dp[i][j]只依赖于dp[i-1][j]和dp[i][j-1],可以优化空间为O(m):

```cpp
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

---

## 二、带障碍物的路径

### 2.1 问题描述

网格中有障碍物,标记为1,空地标记为0。从起点到终点只能经过空地,求路径数。

**输入示例:**
```
[[0,0,0],
 [0,1,0],
 [0,0,0]]
```
输出:2(有2条路径绕过中间的障碍物)

### 2.2 状态转移

**核心思想:**遇到障碍物时,该位置的路径数为0。

```cpp
if (grid[i][j] == 1) {
    dp[i][j] = 0;  // 障碍物,路径数为0
} else {
    dp[i][j] = dp[i-1][j] + dp[i][j-1];
}
```

### 2.3 完整代码

```cpp
#include <iostream>
#include <vector>
using namespace std;

int uniquePathsWithObstacles(vector<vector<int>>& grid) {
    int n = grid.size();
    int m = grid[0].size();

    // 起点或终点是障碍物,无法到达
    if (grid[0][0] == 1 || grid[n-1][m-1] == 1) {
        return 0;
    }

    vector<vector<long long>> dp(n, vector<long long>(m, 0));
    dp[0][0] = 1;

    // 初始化第一列
    for (int i = 1; i < n; i++) {
        if (grid[i][0] == 0) {
            dp[i][0] = dp[i-1][0];
        }
    }

    // 初始化第一行
    for (int j = 1; j < m; j++) {
        if (grid[0][j] == 0) {
            dp[0][j] = dp[0][j-1];
        }
    }

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            if (grid[i][j] == 1) {
                dp[i][j] = 0;
            } else {
                dp[i][j] = dp[i-1][j] + dp[i][j-1];
            }
        }
    }

    return dp[n-1][m-1];
}

int main() {
    int n, m;
    cin >> n >> m;

    vector<vector<int>> grid(n, vector<int>(m));
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> grid[i][j];
        }
    }

    cout << uniquePathsWithObstacles(grid) << endl;
    return 0;
}
```

---

## 三、数字三角形问题

### 3.1 基本数字三角形

**问题描述:**
给定一个数字三角形,从顶部出发,每次可以走到下一层相邻的数字,找一条路径使得路径上数字之和最大。

**示例:**
```
     3
    7 4
   2 4 6
  8 5 9 3

最大和路径:3 → 7 → 4 → 9 = 23
```

### 3.2 状态定义与转移

**状态定义:**
```
dp[i][j] = 从顶部到位置(i,j)的最大路径和
```

**状态转移方程:**
```
dp[i][j] = triangle[i][j] + max(dp[i-1][j-1], dp[i-1][j])
```

**注意边界:**
- 第一列:j=0时,只能从dp[i-1][0]转移
- 最后一列:j=i时,只能从dp[i-1][i-1]转移

### 3.3 完整代码

```cpp
#include <iostream>
#include <algorithm>
using namespace std;

const int MAXN = 1005;
int triangle[MAXN][MAXN];
int dp[MAXN][MAXN];
int n;

int maxPathSum() {
    // 初始化顶点
    dp[0][0] = triangle[0][0];

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 0; j <= i; j++) {
            dp[i][j] = triangle[i][j];

            if (j == 0) {
                // 第一列,只能从正上方来
                dp[i][j] += dp[i-1][0];
            } else if (j == i) {
                // 最后一列,只能从左上方来
                dp[i][j] += dp[i-1][i-1];
            } else {
                // 中间列,取两个方向的最大值
                dp[i][j] += max(dp[i-1][j-1], dp[i-1][j]);
            }
        }
    }

    // 找最后一行的最大值
    int maxSum = dp[n-1][0];
    for (int j = 1; j < n; j++) {
        maxSum = max(maxSum, dp[n-1][j]);
    }

    return maxSum;
}

int main() {
    cin >> n;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j <= i; j++) {
            cin >> triangle[i][j];
        }
    }

    cout << maxPathSum() << endl;
    return 0;
}
```

### 3.4 空间优化

**使用滚动数组优化空间:**

```cpp
int maxPathSum_Optimized() {
    vector<int> dp(n);
    dp[0] = triangle[0][0];

    for (int i = 1; i < n; i++) {
        // 从右往左更新,避免覆盖还需要用的值
        for (int j = i; j >= 0; j--) {
            if (j == 0) {
                dp[j] += triangle[i][j];
            } else if (j == i) {
                dp[j] = dp[j-1] + triangle[i][j];
            } else {
                dp[j] = max(dp[j-1], dp[j]) + triangle[i][j];
            }
        }
    }

    return *max_element(dp.begin(), dp.end());
}
```

**复杂度:**
- 时间复杂度:O(n²)
- 空间复杂度:O(n)

---

## 四、最小路径和

### 4.1 问题描述

给定一个n×m的网格,每个格子有一个非负数。从左上角走到右下角,只能向右或向下,求路径上数字之和的最小值。

**输入示例:**
```
[[1,3,1],
 [1,5,1],
 [4,2,1]]
```
输出:7(路径:1→3→1→1→1)

### 4.2 完整代码

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int minPathSum(vector<vector<int>>& grid) {
    int n = grid.size();
    int m = grid[0].size();

    vector<vector<int>> dp(n, vector<int>(m));
    dp[0][0] = grid[0][0];

    // 初始化第一行
    for (int j = 1; j < m; j++) {
        dp[0][j] = dp[0][j-1] + grid[0][j];
    }

    // 初始化第一列
    for (int i = 1; i < n; i++) {
        dp[i][0] = dp[i-1][0] + grid[i][0];
    }

    // 状态转移
    for (int i = 1; i < n; i++) {
        for (int j = 1; j < m; j++) {
            dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]);
        }
    }

    return dp[n-1][m-1];
}

int main() {
    int n, m;
    cin >> n >> m;

    vector<vector<int>> grid(n, vector<int>(m));
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> grid[i][j];
        }
    }

    cout << minPathSum(grid) << endl;
    return 0;
}
```

---

## 五、计数DP:组合问题

### 5.1 组合数计算

**问题:**计算C(n, k) = n! / (k! × (n-k)!)

**方法1:动态规划(杨辉三角)**

**递推公式:**
```
C(n, k) = C(n-1, k-1) + C(n-1, k)
C(n, 0) = C(n, n) = 1
```

**代码实现:**
```cpp
const int MAXN = 1005;
const int MOD = 1e9 + 7;
long long C[MAXN][MAXN];

void precompute() {
    // 预处理所有组合数
    for (int n = 0; n < MAXN; n++) {
        C[n][0] = C[n][n] = 1;
        for (int k = 1; k < n; k++) {
            C[n][k] = (C[n-1][k-1] + C[n-1][k]) % MOD;
        }
    }
}

int main() {
    precompute();

    int n, k;
    cin >> n >> k;
    cout << C[n][k] << endl;

    return 0;
}
```

**方法2:直接计算(适合单次查询)**

```cpp
long long combination(int n, int k) {
    if (k > n) return 0;
    if (k == 0 || k == n) return 1;

    // 优化:利用C(n,k) = C(n,n-k)
    if (k > n - k) k = n - k;

    long long result = 1;
    for (int i = 0; i < k; i++) {
        result = result * (n - i) / (i + 1);
    }

    return result;
}
```

### 5.2 组合数取模

**使用逆元计算组合数取模:**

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
    // inv[n!] = (n!)^(MOD-2) mod MOD (费马小定理)
    inv[MAXN-1] = pow_mod(fact[MAXN-1], MOD-2, MOD);

    // 递推计算其他逆元
    for (int i = MAXN-2; i >= 0; i--) {
        inv[i] = inv[i+1] * (i+1) % MOD;
    }
}

long long C_mod(int n, int k) {
    if (k > n || k < 0) return 0;
    return fact[n] * inv[k] % MOD * inv[n-k] % MOD;
}

int main() {
    precompute_factorials();

    int n, k;
    cin >> n >> k;
    cout << C_mod(n, k) << endl;

    return 0;
}
```

---

## 六、计数DP:排列问题

### 6.1 爬楼梯问题

**问题描述:**
爬n级楼梯,每次可以爬1级或2级,求有多少种不同的爬法?

**状态定义:**
```
dp[i] = 爬到第i级楼梯的方法数
```

**状态转移:**
```
dp[i] = dp[i-1] + dp[i-2]
```
(从第i-1级爬1级,或从第i-2级爬2级)

**完整代码:**
```cpp
#include <iostream>
#include <vector>
using namespace std;

const int MOD = 1e9 + 7;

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

// 空间优化版本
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

int main() {
    int n;
    cin >> n;
    cout << climbStairs(n) << endl;
    return 0;
}
```

### 6.2 不同子序列数量

**问题描述:**
给定字符串s和t,计算s的子序列中t出现的个数。

**示例:**
```
s = "rabbbit", t = "rabbit"
输出:3
```

**状态定义:**
```
dp[i][j] = s[0..i-1]的子序列中t[0..j-1]出现的次数
```

**状态转移:**
```cpp
if (s[i-1] == t[j-1]) {
    dp[i][j] = dp[i-1][j-1] + dp[i-1][j];
    // 选择s[i-1]匹配 + 不选择s[i-1]
} else {
    dp[i][j] = dp[i-1][j];
    // 不能匹配,只能不选
}
```

**完整代码:**
```cpp
#include <iostream>
#include <vector>
#include <string>
using namespace std;

int numDistinct(string s, string t) {
    int n = s.length();
    int m = t.length();

    // 使用long long防止溢出
    vector<vector<long long>> dp(n+1, vector<long long>(m+1, 0));

    // 初始化:空字符串是任何字符串的一个子序列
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

int main() {
    string s, t;
    cin >> s >> t;
    cout << numDistinct(s, t) << endl;
    return 0;
}
```

---

## 七、硬币组合问题

### 7.1 硬币组合II

**问题描述:**
给定不同面额的硬币coins和总金额amount,求组成amount的硬币组合数。

**示例:**
```
coins = [1, 2, 5], amount = 5
输出:4
解释:[5], [2,2,1], [2,1,1,1], [1,1,1,1,1]
```

**状态定义:**
```
dp[i] = 组成金额i的组合数
```

**完整代码:**
```cpp
#include <iostream>
#include <vector>
using namespace std;

int change(int amount, vector<int>& coins) {
    vector<long long> dp(amount + 1, 0);
    dp[0] = 1;  // 金额为0,有1种方案(不选任何硬币)

    // 完全背包(求组合数)
    for (int coin : coins) {
        for (int i = coin; i <= amount; i++) {
            dp[i] += dp[i - coin];
        }
    }

    return dp[amount];
}

int main() {
    int amount, n;
    cin >> amount >> n;

    vector<int> coins(n);
    for (int i = 0; i < n; i++) {
        cin >> coins[i];
    }

    cout << change(amount, coins) << endl;
    return 0;
}
```

### 7.2 组合与排列的区别

**组合:顺序不重要**
```cpp
// [1,2]和[2,1]算同一种
int combinations(int amount, vector<int>& coins) {
    vector<int> dp(amount + 1, 0);
    dp[0] = 1;

    // 先枚举物品
    for (int coin : coins) {
        for (int i = coin; i <= amount; i++) {
            dp[i] += dp[i - coin];
        }
    }

    return dp[amount];
}
```

**排列:顺序重要**
```cpp
// [1,2]和[2,1]算两种
int permutations(int amount, vector<int>& coins) {
    vector<int> dp(amount + 1, 0);
    dp[0] = 1;

    // 先枚举金额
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

**关键区别:**
- 组合:外层循环物品,内层循环容量
- 排列:外层循环容量,内层循环物品

---

## 八、最长上升子序列的方案数

### 8.1 问题描述

求数组的最长上升子序列(LIS)的长度,以及有多少种不同的LIS。

**示例:**
```
nums = [1,3,5,4,7]
LIS长度:4
方案数:2 ([1,3,5,7]和[1,3,4,7])
```

### 8.2 完整代码

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

pair<int, int> lengthOfLIS_WithCount(vector<int>& nums) {
    int n = nums.size();
    vector<int> dp(n, 1);      // dp[i] = 以nums[i]结尾的LIS长度
    vector<int> count(n, 1);   // count[i] = 以nums[i]结尾的LIS方案数

    int maxLen = 1;

    for (int i = 1; i < n; i++) {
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

int main() {
    int n;
    cin >> n;

    vector<int> nums(n);
    for (int i = 0; i < n; i++) {
        cin >> nums[i];
    }

    auto [length, count] = lengthOfLIS_WithCount(nums);
    cout << "LIS长度:" << length << endl;
    cout << "方案数:" << count << endl;

    return 0;
}
```

---

## 九、课堂练习

### 练习1:网格路径计数

**题目:**计算从n×m网格的左上角到右下角的路径数,每次只能向右或向下移动。

**输入:**
```
3 3
```

**输出:**
```
6
```

### 练习2:数字三角形

**题目:**求数字三角形从顶到底的最大路径和。

**输入:**
```
4
3
7 4
2 4 6
8 5 9 3
```

**输出:**
```
23
```

### 练习3:组合数计算

**题目:**实现组合数C(n,k)的预处理和查询。

**输入:**
```
5 2
```

**输出:**
```
10
```

---

## 十、作业

### 基础题

1. **不同路径(LeetCode 62)**
   - 链接:https://leetcode.cn/problems/unique-paths/
   - 难度:中等
   - 知识点:路径DP基础

2. **不同路径II(LeetCode 63)**
   - 链接:https://leetcode.cn/problems/unique-paths-ii/
   - 难度:中等
   - 知识点:带障碍物的路径DP

3. **三角形最小路径和(LeetCode 120)**
   - 链接:https://leetcode.cn/problems/triangle/
   - 难度:中等
   - 知识点:数字三角形

4. **爬楼梯(LeetCode 70)**
   - 链接:https://leetcode.cn/problems/climbing-stairs/
   - 难度:简单
   - 知识点:计数DP基础

### 进阶题

1. **不同的子序列(LeetCode 115)**
   - 链接:https://leetcode.cn/problems/distinct-subsequences/
   - 难度:困难
   - 知识点:序列计数DP

2. **硬币兑换II(LeetCode 518)**
   - 链接:https://leetcode.cn/problems/coin-change-2/
   - 难度:中等
   - 知识点:完全背包计数

3. **组合总和IV(LeetCode 377)**
   - 链接:https://leetcode.cn/problems/combination-sum-iv/
   - 难度:中等
   - 知识点:排列计数

4. **最长递增子序列的个数(LeetCode 673)**
   - 链接:https://leetcode.cn/problems/number-of-longest-increasing-subsequence/
   - 难度:中等
   - 知识点:LIS方案数

### 挑战题

1. **统计所有可行路径(LeetCode 1575)**
   - 链接:https://leetcode.cn/problems/count-all-possible-routes/
   - 难度:困难
   - 知识点:带限制的路径计数

2. **整数拆分(洛谷 P1466)**
   - 链接:https://www.luogu.com.cn/problem/P1466
   - 难度:普及/提高-
   - 知识点:整数划分

3. **数位DP入门(洛谷 P2602)**
   - 链接:https://www.luogu.com.cn/problem/P2602
   - 难度:提高+/省选-
   - 知识点:数位DP

4. **最小路径和(LeetCode 64)**
   - 链接:https://leetcode.cn/problems/minimum-path-sum/
   - 难度:中等
   - 知识点:网格路径和

---

## 十一、参考资源

1. 《算法竞赛进阶指南》- 计数类DP
2. OI Wiki - 计数DP:https://oi-wiki.org/dp/count/
3. LeetCode DP专题:https://leetcode.cn/tag/dynamic-programming/
4. 洛谷题单 - 路径DP:https://www.luogu.com.cn/training/list

---

## 课后思考

1. 路径DP和其他DP有什么不同?
2. 组合数和排列数在DP中如何区分?
3. 如何优化计数DP的空间复杂度?
4. 大数取模时如何处理除法?
5. 为什么组合用"先物品后容量",排列用"先容量后物品"?

---

## 知识点总结

| 问题类型 | 状态定义 | 转移方程 | 应用场景 |
|---------|---------|---------|---------|
| 网格路径 | dp[i][j]=到(i,j)的路径数 | dp[i-1][j]+dp[i][j-1] | 基础路径计数 |
| 数字三角形 | dp[i][j]=到(i,j)的最优值 | max(dp[i-1][j-1],dp[i-1][j])+val | 带权路径 |
| 组合计数 | C[n][k]=C(n,k) | C[n-1][k-1]+C[n-1][k] | 杨辉三角 |
| 序列计数 | dp[i][j]=s[..i]中t[..j]的个数 | 选或不选 | 子序列计数 |
| 硬币组合 | dp[i]=组成i的方案数 | 完全背包 | 组合问题 |

---

**下节预告:**第58课将学习DP优化技巧,包括滚动数组、单调队列优化等。
