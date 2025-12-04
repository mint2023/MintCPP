# 数论基础 - 质数与GCD - 学习笔记

**课程编号**：CSP-J-NEW-04
**学习时间**：2小时
**前置知识**：数组基础、递归基础

---

## 一、核心概念

### 1.1 质数（素数）

**定义**：在大于1的自然数中,除了1和它本身以外不再有其他因数的数称为质数(Prime Number)。

**合数**：除了1和它本身还有其他因数的数称为合数(Composite Number)。

**特殊情况**:
- 1既不是质数也不是合数
- 2是最小的质数,也是唯一的偶质数

**前20个质数**:
```
2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
31, 37, 41, 43, 47, 53, 59, 61, 67, 71
```

### 1.2 最大公约数(GCD)

**定义**：能够同时整除两个整数a和b的最大正整数。

**记作**：gcd(a, b) 或 (a, b)

**示例**:
- gcd(12, 18) = 6
- gcd(15, 25) = 5
- gcd(7, 13) = 1(互质)

### 1.3 最小公倍数(LCM)

**定义**：能够同时被两个整数a和b整除的最小正整数。

**记作**：lcm(a, b) 或 [a, b]

**与GCD的关系**:
```
lcm(a, b) = a × b / gcd(a, b)
```

---

## 二、质数判断

### 2.1 基本试除法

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

**时间复杂度**: O(n) - 太慢!

### 2.2 优化到√n

**数学原理**: 如果n有因数,那么必有一个因数 ≤ √n

**证明**: 假设n = a × b,且a ≤ b,则 a ≤ √n ≤ b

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

**时间复杂度**: O(√n) - 大幅提升!

**优化要点**:
1. 特判2,排除所有偶数
2. 只检查到√n
3. 只检查奇数因子

### 2.3 完整实现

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

// 统计区间质数个数
int countPrimes(int left, int right) {
    int count = 0;
    for (int i = left; i <= right; i++) {
        if (isPrime(i)) count++;
    }
    return count;
}

int main() {
    int n;
    cin >> n;
    cout << (isPrime(n) ? "YES" : "NO") << endl;
    return 0;
}
```

---

## 三、最大公约数(GCD)

### 3.1 暴力求解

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

**时间复杂度**: O(min(a, b)) - 效率低

### 3.2 欧几里得算法(辗转相除法)

**核心思想**: gcd(a, b) = gcd(b, a % b)

**数学原理**:
设a = bq + r(其中q是商,r是余数)
则gcd(a, b) = gcd(b, r)

**递归实现**:
```cpp
int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}
```

**非递归实现**:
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

**时间复杂度**: O(log(min(a, b))) - 非常高效!

**示例过程**:
```
gcd(48, 18)
= gcd(18, 48 % 18) = gcd(18, 12)
= gcd(12, 18 % 12) = gcd(12, 6)
= gcd(6, 12 % 6) = gcd(6, 0)
= 6
```

### 3.3 C++内置函数

```cpp
#include <algorithm>
using namespace std;

int main() {
    int a = 48, b = 18;
    int g = __gcd(a, b);  // C++内置函数
    cout << g << endl;     // 输出: 6
    return 0;
}
```

### 3.4 完整代码

```cpp
#include <iostream>
using namespace std;

// 欧几里得算法
int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}

// 最小公倍数
int lcm(int a, int b) {
    return a / gcd(a, b) * b;  // 先除后乘,避免溢出
}

int main() {
    int a, b;
    cin >> a >> b;

    cout << "GCD: " << gcd(a, b) << endl;
    cout << "LCM: " << lcm(a, b) << endl;

    return 0;
}
```

---

## 四、互质

### 4.1 定义

**互质**: 如果gcd(a, b) = 1,则称a和b互质(Coprime或Relatively Prime)。

**示例**:
- 8和15互质(gcd = 1)
- 9和16互质(gcd = 1)
- 6和9不互质(gcd = 3)

### 4.2 互质的性质

| 性质 | 说明 |
|------|------|
| 1与任何正整数互质 | gcd(1, n) = 1 |
| 两个不同的质数一定互质 | gcd(p, q) = 1 |
| 相邻的两个正整数一定互质 | gcd(n, n+1) = 1 |

---

## 五、质因数分解

### 5.1 算术基本定理

**定理**: 任何大于1的正整数都可以唯一地表示为若干质数的乘积。

**示例**:
- 12 = 2² × 3
- 60 = 2² × 3 × 5
- 100 = 2² × 5²

### 5.2 质因数分解算法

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

    // 如果n>1,说明n本身是质数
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

**时间复杂度**: O(√n)

**算法要点**:
1. 先处理因子2
2. 然后检查奇数因子到√n
3. 最后处理剩余的大质因数

### 5.3 应用: 求因数个数

**公式**: 如果n = p₁^a₁ × p₂^a₂ × ... × pₖ^aₖ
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

**示例**:
- 12 = 2² × 3¹,因数个数 = (2+1) × (1+1) = 6
- 因数: 1, 2, 3, 4, 6, 12

---

## 六、常见错误与解决

### 错误1: 质数判断效率低

**错误代码**:
```cpp
bool isPrime(int n) {
    for (int i = 2; i < n; i++) {  // 检查到n-1
        if (n % i == 0) return false;
    }
    return true;
}
```

**正确代码**:
```cpp
bool isPrime(int n) {
    if (n < 2) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;
    for (int i = 3; i * i <= n; i += 2) {  // 只检查到√n
        if (n % i == 0) return false;
    }
    return true;
}
```

### 错误2: LCM计算溢出

**错误代码**:
```cpp
int lcm(int a, int b) {
    return a * b / gcd(a, b);  // a*b可能溢出
}
```

**正确代码**:
```cpp
int lcm(int a, int b) {
    return a / gcd(a, b) * b;  // 先除后乘,避免溢出
}
```

### 错误3: 质因数分解遗漏大质因数

**错误代码**:
```cpp
for (int i = 2; i * i <= n; i++) {
    // ...分解
}
// 忘记处理剩余的n!
```

**正确代码**:
```cpp
for (int i = 2; i * i <= n; i++) {
    // ...分解
}
// 如果n>1,说明n本身是质数
if (n > 1) {
    factors.push_back({n, 1});
}
```

---

## 七、重点知识总结

### 知识点对照表

| 知识点 | 要点 | 时间复杂度 |
|--------|------|-----------|
| 质数判断(基础) | 试除法 | O(n) |
| 质数判断(优化) | 只检查到√n | O(√n) |
| GCD(暴力) | 枚举公约数 | O(min(a,b)) |
| GCD(欧几里得) | 辗转相除法 | O(log(min(a,b))) |
| LCM | a×b/gcd | O(log(min(a,b))) |
| 质因数分解 | 试除法 | O(√n) |

### 公式汇总

| 名称 | 公式 |
|------|------|
| 欧几里得算法 | gcd(a, b) = gcd(b, a%b) |
| GCD与LCM关系 | lcm(a, b) = a×b/gcd(a,b) |
| 因数个数 | (a₁+1)×(a₂+1)×...×(aₖ+1) |

---

## 八、典型例题分析

### 例题1: 质因数分解(洛谷P1075)

**题目**: 已知正整数n是两个不同质数的乘积,试求出较大的那个质数。

**思路**:
1. 从2开始试除
2. 找到第一个质因数p
3. n/p就是较大的质因数

**代码**:
```cpp
int main() {
    long long n;
    cin >> n;

    for (long long i = 2; i * i <= n; i++) {
        if (n % i == 0) {
            cout << n / i << endl;
            break;
        }
    }
    return 0;
}
```

### 例题2: 最大公约数和最小公倍数问题(洛谷P1029)

**题目**: 给定两个数的最大公约数x和最小公倍数y,求满足条件的数对(a,b)有多少组。

**思路**:
1. a×b = x×y
2. gcd(a, b) = x
3. 设a=xm, b=xn,其中m和n互质
4. 枚举x的所有因数对

### 例题3: 区间质数统计

**题目**: 统计[L, R]区间内质数的个数。

**思路**:
使用优化的质数判断函数,逐个判断

**代码**:
```cpp
int countPrimes(int left, int right) {
    int count = 0;
    for (int i = left; i <= right; i++) {
        if (isPrime(i)) count++;
    }
    return count;
}
```

---

## 九、课后作业

### 必做题

#### 1. 洛谷 P1075: 质因数分解
- **题目链接**: https://www.luogu.com.cn/problem/P1075
- **知识点**: 质因数分解
- **难度**: 入门
- **提示**: 从2开始试除,找到第一个质因数

#### 2. 洛谷 P1029: 最大公约数和最小公倍数问题
- **题目链接**: https://www.luogu.com.cn/problem/P1029
- **知识点**: GCD、LCM
- **难度**: 普及-
- **提示**: 利用a×b=gcd×lcm

### 选做题

#### 3. 洛谷 P1414: 又是毕业季II
- **题目链接**: https://www.luogu.com.cn/problem/P1414
- **知识点**: 因数个数
- **难度**: 普及/提高-
- **提示**: 预处理每个数的因数个数

#### 4. 洛谷 P2367: 语文成绩
- **题目链接**: https://www.luogu.com.cn/problem/P2367
- **知识点**: GCD性质
- **难度**: 普及-
- **提示**: 差分+GCD

---

## 十、扩展知识

### 1. 扩展欧几里得算法

**贝祖等式**: 对于任意整数a和b,存在整数x和y,使得:
ax + by = gcd(a, b)

**代码**:
```cpp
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

### 2. 欧拉函数

**定义**: φ(n)表示小于等于n的正整数中与n互质的数的个数。

**性质**:
- φ(1) = 1
- 如果n是质数,φ(n) = n-1
- 如果n = p^k,φ(n) = p^k - p^(k-1)

### 3. 质数定理

**定理**: 不超过x的质数个数约为 x/ln(x)

---

## 十一、调试技巧

### 1. 测试边界情况

```cpp
// 测试用例
isPrime(1)  // false
isPrime(2)  // true
isPrime(4)  // false
gcd(0, 5)   // 5
gcd(12, 18) // 6
```

### 2. 打印中间结果

```cpp
void debugGCD(int a, int b) {
    cout << "gcd(" << a << ", " << b << ")" << endl;
    if (b == 0) {
        cout << "Result: " << a << endl;
        return;
    }
    debugGCD(b, a % b);
}
```

---

## 十二、学习检查清单

完成本节课后,你应该能够:

- [ ] 理解质数和合数的概念
- [ ] 掌握优化的质数判断方法
- [ ] 理解欧几里得算法的原理
- [ ] 能够计算GCD和LCM
- [ ] 能够对整数进行质因数分解
- [ ] 理解互质的概念
- [ ] 独立完成洛谷P1075和P1029

---

**笔记版本**: v1.0
**最后更新**: 2025-11-24
**字数统计**: 约5500字
