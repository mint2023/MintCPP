# 数论基础 - 质数与GCD

## 课程基本信息

**课程编号**：CSP-J-NEW-04
**课程名称**：数论基础 - 质数与GCD
**所属阶段**：第一阶段 - C++基础与基本算法
**所属模块**：模块一 - 数学基础
**课时安排**：2小时
**前置知识**：第08课 - 数组基础，第11课 - 递归基础

---

## 教学目标

### 知识目标
1. 理解质数（素数）的概念和性质
2. 掌握质数判断的多种方法
3. 理解最大公约数（GCD）和最小公倍数（LCM）的概念
4. 掌握欧几里得算法（辗转相除法）
5. 理解互质的概念和应用
6. 掌握质因数分解的方法

### 能力目标
1. 能够判断一个数是否为质数
2. 能够计算两个数的GCD和LCM
3. 能够对整数进行质因数分解
4. 能够解决数论相关的基础问题
5. 培养数学建模和优化思维

### 素养目标
1. 培养数学抽象思维
2. 建立算法优化意识
3. 培养严谨的数学证明能力

---

## 知识点详解

### 1. 质数（素数）

#### 1.1 质数的定义

**定义**：在大于1的自然数中，除了1和它本身以外不再有其他因数的数称为质数（Prime Number）。

**合数**：除了1和它本身还有其他因数的数称为合数（Composite Number）。

**特殊**：
- 1既不是质数也不是合数
- 2是最小的质数，也是唯一的偶质数

**前20个质数**：
```
2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71
```

#### 1.2 质数判断（试除法）

**基本思路**：检查2到n-1是否有n的因数

```cpp
bool isPrime(int n) {
    if (n < 2) return false;
    for (int i = 2; i < n; i++) {
        if (n % i == 0) {
            return false;
        }
    }
    return true;
}
```

**时间复杂度**：O(n)

#### 1.3 优化1：只检查到√n

**数学原理**：如果n有因数，那么必有一个因数 ≤ √n

**证明**：
假设n = a × b，且a ≤ b
则 a ≤ √n ≤ b

```cpp
bool isPrime(int n) {
    if (n < 2) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;  // 偶数一定不是质数

    for (int i = 3; i * i <= n; i += 2) {  // 只检查奇数
        if (n % i == 0) {
            return false;
        }
    }
    return true;
}
```

**时间复杂度**：O(√n)

#### 1.4 优化2：只检查质数因子

**原理**：只需要检查 ≤ √n 的质数即可

```cpp
#include <vector>
using namespace std;

vector<int> primes;  // 预先存储的质数表

bool isPrimeFast(int n) {
    if (n < 2) return false;
    for (int p : primes) {
        if (p * p > n) break;
        if (n % p == 0) return false;
    }
    return true;
}
```

#### 1.5 判断区间内的质数个数

```cpp
#include <iostream>
using namespace std;

bool isPrime(int n) {
    if (n < 2) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;

    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) return false;
    }
    return true;
}

int countPrimes(int left, int right) {
    int count = 0;
    for (int i = left; i <= right; i++) {
        if (isPrime(i)) count++;
    }
    return count;
}

int main() {
    int left, right;
    cin >> left >> right;
    cout << "质数个数：" << countPrimes(left, right) << endl;
    return 0;
}
```

### 2. 最大公约数（GCD）

#### 2.1 GCD的定义

**最大公约数**（Greatest Common Divisor）：能够同时整除两个整数a和b的最大正整数。

**记作**：gcd(a, b) 或 (a, b)

**示例**：
- gcd(12, 18) = 6
- gcd(15, 25) = 5
- gcd(7, 13) = 1（互质）

#### 2.2 暴力求解

```cpp
int gcd(int a, int b) {
    int result = 1;
    int minVal = min(a, b);

    for (int i = 1; i <= minVal; i++) {
        if (a % i == 0 && b % i == 0) {
            result = i;
        }
    }
    return result;
}
```

**时间复杂度**：O(min(a, b))

#### 2.3 欧几里得算法（辗转相除法）

**核心思想**：gcd(a, b) = gcd(b, a % b)

**数学原理**：
设a = bq + r（其中q是商，r是余数）
则gcd(a, b) = gcd(b, r)

**递归实现**：
```cpp
int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}
```

**非递归实现**：
```cpp
int gcd(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}
```

**时间复杂度**：O(log(min(a, b)))

**示例**：
```
gcd(48, 18)
= gcd(18, 48 % 18) = gcd(18, 12)
= gcd(12, 18 % 12) = gcd(12, 6)
= gcd(6, 12 % 6) = gcd(6, 0)
= 6
```

#### 2.4 C++内置函数

```cpp
#include <algorithm>
using namespace std;

int main() {
    int a = 48, b = 18;
    int g = __gcd(a, b);  // C++内置函数
    cout << g << endl;     // 输出：6
    return 0;
}
```

### 3. 最小公倍数（LCM）

#### 3.1 LCM的定义

**最小公倍数**（Least Common Multiple）：能够同时被两个整数a和b整除的最小正整数。

**记作**：lcm(a, b) 或 [a, b]

**示例**：
- lcm(12, 18) = 36
- lcm(4, 6) = 12

#### 3.2 与GCD的关系

**公式**：lcm(a, b) = a × b / gcd(a, b)

**证明**：
设gcd(a, b) = g，则a = gm，b = gn，其中m和n互质
lcm(a, b) = gmn = a × b / g

```cpp
int lcm(int a, int b) {
    return a / gcd(a, b) * b;  // 先除后乘，避免溢出
}
```

**注意**：先除后乘可以避免中间结果溢出

### 4. 互质

#### 4.1 互质的定义

**定义**：如果gcd(a, b) = 1，则称a和b互质（Coprime或Relatively Prime）。

**示例**：
- 8和15互质（gcd = 1）
- 9和16互质（gcd = 1）
- 6和9不互质（gcd = 3）

#### 4.2 互质的性质

1. 1与任何正整数互质
2. 两个不同的质数一定互质
3. 相邻的两个正整数一定互质
4. 如果a和b互质，b和c互质，a和c不一定互质

#### 4.3 欧拉函数（选学）

**欧拉函数φ(n)**：小于等于n的正整数中与n互质的数的个数

**示例**：
- φ(6) = 2（1和5与6互质）
- φ(7) = 6（7是质数，1-6都与7互质）

### 5. 质因数分解

#### 5.1 算术基本定理

**定理**：任何大于1的正整数都可以唯一地表示为若干质数的乘积。

**示例**：
- 12 = 2² × 3
- 60 = 2² × 3 × 5
- 100 = 2² × 5²

#### 5.2 质因数分解算法

```cpp
#include <iostream>
#include <vector>
using namespace std;

// 对n进行质因数分解
vector<pair<int, int>> factorize(int n) {
    vector<pair<int, int>> factors;  // <质因数, 指数>

    // 处理因子2
    if (n % 2 == 0) {
        int count = 0;
        while (n % 2 == 0) {
            count++;
            n /= 2;
        }
        factors.push_back({2, count});
    }

    // 处理奇数因子
    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) {
            int count = 0;
            while (n % i == 0) {
                count++;
                n /= i;
            }
            factors.push_back({i, count});
        }
    }

    // 如果n>1，说明n本身是质数
    if (n > 1) {
        factors.push_back({n, 1});
    }

    return factors;
}

void printFactorization(int n) {
    vector<pair<int, int>> factors = factorize(n);

    cout << n << " = ";
    for (int i = 0; i < factors.size(); i++) {
        if (i > 0) cout << " × ";
        cout << factors[i].first;
        if (factors[i].second > 1) {
            cout << "^" << factors[i].second;
        }
    }
    cout << endl;
}

int main() {
    int n;
    cin >> n;
    printFactorization(n);
    return 0;
}
```

**时间复杂度**：O(√n)

#### 5.3 应用：求因数个数

**公式**：如果n = p₁^a₁ × p₂^a₂ × ... × pₖ^aₖ
则因数个数 = (a₁+1) × (a₂+1) × ... × (aₖ+1)

```cpp
int countDivisors(int n) {
    vector<pair<int, int>> factors = factorize(n);
    int count = 1;
    for (auto& p : factors) {
        count *= (p.second + 1);
    }
    return count;
}
```

**示例**：
- 12 = 2² × 3¹，因数个数 = (2+1) × (1+1) = 6
- 因数：1, 2, 3, 4, 6, 12

### 6. 扩展欧几里得算法（选学）

#### 6.1 贝祖等式

**定理**：对于任意整数a和b，存在整数x和y，使得：
ax + by = gcd(a, b)

#### 6.2 扩展欧几里得算法

```cpp
// 求gcd(a, b)，同时求出x和y，使得ax + by = gcd(a, b)
int extgcd(int a, int b, int& x, int& y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    int g = extgcd(b, a % b, y, x);
    y -= (a / b) * x;
    return g;
}
```

---

## 重点与难点

### 重点内容

1. **质数判断**
   - 试除法
   - 优化到√n

2. **欧几里得算法**
   - 递归实现
   - 非递归实现

3. **GCD与LCM的关系**
   - lcm(a, b) = a × b / gcd(a, b)

4. **质因数分解**
   - 算法实现
   - 应用

### 难点分析

#### 难点1：欧几里得算法的理解

**突破方法**：
1. 手算几个例子
2. 理解"余数"的作用
3. 画递归树

#### 难点2：质因数分解

**突破方法**：
1. 理解算术基本定理
2. 注意处理剩余的质因数
3. 注意指数的统计

#### 难点3：优化算法

**突破方法**：
1. 理解√n的数学原理
2. 注意边界条件
3. 多做性能对比

---

## 课堂练习

### 练习1：质数判断（基础）

**题目**：输入一个正整数n，判断它是否为质数。

### 练习2：GCD计算（基础）

**题目**：输入两个正整数a和b，计算它们的最大公约数。

### 练习3：质因数分解（中等）

**题目**：输入一个正整数n，输出它的质因数分解式。

### 练习4：互质数对（中等）

**题目**：输入n，计算1到n中有多少对互质的数对(i, j)，其中i < j。

---

## 课后习题

### 洛谷 P1075：质因数分解
**链接**：https://www.luogu.com.cn/problem/P1075
**知识点**：质因数分解
**难度**：入门

### 洛谷 P1029：最大公约数和最小公倍数问题
**链接**：https://www.luogu.com.cn/problem/P1029
**知识点**：GCD、LCM
**难度**：普及-

### 洛谷 P1414：又是毕业季II
**链接**：https://www.luogu.com.cn/problem/P1414
**知识点**：因数个数
**难度**：普及/提高-

### 洛谷 P2367：语文成绩
**链接**：https://www.luogu.com.cn/problem/P2367
**知识点**：GCD性质
**难度**：普及-

---

## 扩展资源

### 推荐阅读

1. **OI Wiki - 数论基础**：https://oi-wiki.org/math/number-theory/basic/
2. **OI Wiki - 质数**：https://oi-wiki.org/math/number-theory/prime/

---

## 思维导图

```
数论基础-质数与GCD
├── 质数
│   ├── 定义
│   ├── 判断方法
│   │   ├── 试除法
│   │   ├── 优化到√n
│   │   └── 只检查质数
│   └── 性质
├── 最大公约数（GCD）
│   ├── 定义
│   ├── 暴力算法
│   ├── 欧几里得算法
│   │   ├── 递归实现
│   │   └── 非递归实现
│   └── 时间复杂度：O(log n)
├── 最小公倍数（LCM）
│   ├── 定义
│   └── 与GCD关系
├── 互质
│   ├── 定义：gcd=1
│   ├── 性质
│   └── 欧拉函数
└── 质因数分解
    ├── 算术基本定理
    ├── 分解算法
    └── 应用：因数个数
```

---

## 教学反思

### 学生常见问题

1. **欧几里得算法理解困难**
2. **质因数分解的边界条件处理**
3. **GCD和LCM的关系记忆混淆**
4. **√n优化的数学原理不清楚**

### 教学改进建议

1. **用手算演示欧几里得算法**
2. **画图展示因数分布**
3. **提供丰富的例题**
4. **强调算法优化的重要性**

---

**课程文档版本**：v1.0
**最后更新时间**：2025-11-23
**文档作者**：CSP-J教学组
