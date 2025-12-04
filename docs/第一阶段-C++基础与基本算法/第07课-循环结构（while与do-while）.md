# 第07课：循环结构（while与do-while）

## 课程基本信息

**课程编号**：CSP-J-07
**课程名称**：循环结构（while与do-while）
**所属阶段**：第一阶段 - C++基础与基本算法
**所属模块**：模块二 - 程序流程控制
**课时安排**：2小时
**前置知识**：第06课 - 循环结构（for循环）

---

## 教学目标

### 知识目标
1. 掌握while循环的语法和使用
2. 掌握do-while循环的语法和使用
3. 理解三种循环的区别和适用场景
4. 掌握break和continue语句的使用
5. 理解循环控制语句的作用
6. 掌握无限循环和循环嵌套

### 能力目标
1. 能够根据问题选择合适的循环结构
2. 能够使用break和continue控制循环
3. 能够处理未知次数的循环问题
4. 能够优化和改进循环代码
5. 培养算法设计和优化能力

### 素养目标
1. 培养灵活运用循环的思维
2. 建立循环优化意识
3. 培养代码简洁性意识

---

## 知识点详解

### 1. while循环

#### 1.1 基本语法

```cpp
while (条件表达式) {
    循环体语句;
}
```

**执行流程**：
```
1. 判断条件表达式
2. 如果条件为真：
   a. 执行循环体
   b. 返回步骤1
3. 如果条件为假：跳出循环
```

**特点**：
- 先判断后执行
- 如果初始条件为假，一次都不执行
- 适合不确定循环次数的情况

#### 1.2 基本示例

**示例1：输出1-10**
```cpp
#include <iostream>
using namespace std;

int main() {
    int i = 1;

    while (i <= 10) {
        cout << i << " ";
        i++;  // 不要忘记更新！
    }
    cout << endl;

    return 0;
}
// 输出：1 2 3 4 5 6 7 8 9 10
```

**示例2：求和**
```cpp
int n;
cin >> n;

int sum = 0;
int i = 1;

while (i <= n) {
    sum += i;
    i++;
}

cout << sum << endl;
```

**示例3：阶乘**
```cpp
int n;
cin >> n;

long long factorial = 1;
int i = 1;

while (i <= n) {
    factorial *= i;
    i++;
}

cout << factorial << endl;
```

#### 1.3 while vs for

**for循环适合**：
- 循环次数确定
- 有明确的计数器
- 循环变量规律变化

```cpp
// 适合用for
for (int i = 1; i <= 100; i++) {
    cout << i << endl;
}
```

**while循环适合**：
- 循环次数不确定
- 根据条件判断是否继续
- 没有固定的计数模式

```cpp
// 适合用while
int num;
cin >> num;

while (num != 0) {
    // 处理num
    cin >> num;  // 继续输入
}
```

**for转while**：
```cpp
// for循环
for (int i = 1; i <= 10; i++) {
    cout << i << endl;
}

// 等价的while循环
int i = 1;          // 初始化
while (i <= 10) {   // 条件判断
    cout << i << endl;
    i++;            // 更新
}
```

#### 1.4 while的典型应用

**应用1：读入未知数量的数据**
```cpp
int num;

while (cin >> num) {  // 读入成功则继续
    // 处理num
    cout << num * 2 << endl;
}
```

**应用2：菜单循环**
```cpp
int choice;

while (true) {
    cout << "1. 开始游戏" << endl;
    cout << "2. 退出" << endl;
    cin >> choice;

    if (choice == 1) {
        cout << "游戏开始..." << endl;
    } else if (choice == 2) {
        break;  // 退出循环
    }
}
```

**应用3：数字处理**
```cpp
// 计算数字的位数
int n;
cin >> n;

int count = 0;
while (n > 0) {
    count++;
    n /= 10;
}

cout << "位数：" << count << endl;
```

**应用4：最大公约数（辗转相除法）**
```cpp
int a, b;
cin >> a >> b;

while (b != 0) {
    int temp = a % b;
    a = b;
    b = temp;
}

cout << "最大公约数：" << a << endl;
```

### 2. do-while循环

#### 2.1 基本语法

```cpp
do {
    循环体语句;
} while (条件表达式);
```

**执行流程**：
```
1. 执行循环体
2. 判断条件表达式
3. 如果条件为真：返回步骤1
4. 如果条件为假：跳出循环
```

**特点**：
- 先执行后判断
- 至少执行一次循环体
- 适合"先做再判断"的场景

#### 2.2 基本示例

**示例1：输出1-10**
```cpp
#include <iostream>
using namespace std;

int main() {
    int i = 1;

    do {
        cout << i << " ";
        i++;
    } while (i <= 10);

    cout << endl;

    return 0;
}
```

**示例2：输入验证**
```cpp
int password;

do {
    cout << "请输入密码：";
    cin >> password;

    if (password != 1234) {
        cout << "密码错误，请重新输入" << endl;
    }
} while (password != 1234);

cout << "密码正确！" << endl;
```

**示例3：菜单系统**
```cpp
int choice;

do {
    cout << "\n=== 主菜单 ===" << endl;
    cout << "1. 查看信息" << endl;
    cout << "2. 修改信息" << endl;
    cout << "3. 删除信息" << endl;
    cout << "0. 退出系统" << endl;
    cout << "请选择：";
    cin >> choice;

    switch (choice) {
        case 1:
            cout << "查看信息..." << endl;
            break;
        case 2:
            cout << "修改信息..." << endl;
            break;
        case 3:
            cout << "删除信息..." << endl;
            break;
        case 0:
            cout << "退出系统" << endl;
            break;
        default:
            cout << "无效选择" << endl;
    }
} while (choice != 0);
```

#### 2.3 while vs do-while

**区别**：
| 特性 | while | do-while |
|------|-------|----------|
| 判断时机 | 先判断后执行 | 先执行后判断 |
| 最少执行次数 | 0次 | 1次 |
| 适用场景 | 可能一次都不执行 | 至少执行一次 |

**示例对比**：
```cpp
int n = 0;

// while：一次都不执行
while (n > 0) {
    cout << "执行" << endl;
    n--;
}
// 无输出

// do-while：至少执行一次
do {
    cout << "执行" << endl;
    n--;
} while (n > 0);
// 输出：执行
```

**选择建议**：
- 需要先判断条件：用while
- 必须先执行一次：用do-while
- 输入验证、菜单系统：用do-while

### 3. break和continue

#### 3.1 break语句

**作用**：立即跳出当前循环

**语法**：
```cpp
break;
```

**示例1：找到目标后退出**
```cpp
int target = 50;
bool found = false;

for (int i = 1; i <= 100; i++) {
    if (i == target) {
        found = true;
        break;  // 找到后立即退出
    }
}

if (found) {
    cout << "找到了" << endl;
}
```

**示例2：输入-1退出**
```cpp
while (true) {
    int num;
    cin >> num;

    if (num == -1) {
        break;  // 输入-1时退出
    }

    cout << "你输入了：" << num << endl;
}
```

**示例3：质数判断优化**
```cpp
int n;
cin >> n;

bool isPrime = true;

for (int i = 2; i * i <= n; i++) {
    if (n % i == 0) {
        isPrime = false;
        break;  // 找到因数后无需继续
    }
}

cout << (isPrime ? "质数" : "合数") << endl;
```

**注意**：break只跳出最内层循环
```cpp
for (int i = 1; i <= 3; i++) {
    for (int j = 1; j <= 3; j++) {
        if (j == 2) {
            break;  // 只跳出内层循环
        }
        cout << i << " " << j << endl;
    }
}

// 输出：
// 1 1
// 2 1
// 3 1
```

#### 3.2 continue语句

**作用**：跳过本次循环剩余部分，进入下一次循环

**语法**：
```cpp
continue;
```

**示例1：跳过偶数**
```cpp
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) {
        continue;  // 跳过偶数
    }
    cout << i << " ";
}
// 输出：1 3 5 7 9
```

**示例2：跳过特定条件**
```cpp
for (int i = 1; i <= 10; i++) {
    if (i == 5) {
        continue;  // 跳过5
    }
    cout << i << " ";
}
// 输出：1 2 3 4 6 7 8 9 10
```

**示例3：输入验证**
```cpp
for (int i = 0; i < 5; i++) {
    int num;
    cin >> num;

    if (num < 0) {
        cout << "输入无效，跳过" << endl;
        continue;  // 跳过负数
    }

    cout << "处理：" << num << endl;
}
```

#### 3.3 break vs continue

| 语句 | 作用 | 循环状态 |
|------|------|----------|
| break | 终止循环 | 完全退出 |
| continue | 跳过本次 | 继续下一次 |

**对比示例**：
```cpp
// break示例
for (int i = 1; i <= 5; i++) {
    if (i == 3) {
        break;
    }
    cout << i << " ";
}
// 输出：1 2

// continue示例
for (int i = 1; i <= 5; i++) {
    if (i == 3) {
        continue;
    }
    cout << i << " ";
}
// 输出：1 2 4 5
```

### 4. 三种循环的对比

#### 4.1 语法对比

**for循环**：
```cpp
for (初始化; 条件; 更新) {
    循环体;
}
```

**while循环**：
```cpp
初始化;
while (条件) {
    循环体;
    更新;
}
```

**do-while循环**：
```cpp
初始化;
do {
    循环体;
    更新;
} while (条件);
```

#### 4.2 应用场景对比

**for循环**：
- 已知循环次数
- 有规律的计数
- 遍历数组

**while循环**：
- 未知循环次数
- 条件复杂
- 可能一次都不执行

**do-while循环**：
- 至少执行一次
- 输入验证
- 菜单系统

#### 4.3 互相转换

**for → while**：
```cpp
// for循环
for (int i = 1; i <= 10; i++) {
    cout << i << endl;
}

// 转为while
int i = 1;
while (i <= 10) {
    cout << i << endl;
    i++;
}
```

**while → do-while**：
```cpp
// while循环
int i = 1;
while (i <= 10) {
    cout << i << endl;
    i++;
}

// 转为do-while
int i = 1;
if (i <= 10) {  // 确保至少执行一次的条件
    do {
        cout << i << endl;
        i++;
    } while (i <= 10);
}
```

### 5. 循环的综合应用

#### 5.1 数字处理

**问题1：反转数字**
```cpp
int n;
cin >> n;

int reversed = 0;
while (n > 0) {
    reversed = reversed * 10 + n % 10;
    n /= 10;
}

cout << reversed << endl;
```

**问题2：回文数判断**
```cpp
int n;
cin >> n;

int original = n;
int reversed = 0;

while (n > 0) {
    reversed = reversed * 10 + n % 10;
    n /= 10;
}

if (original == reversed) {
    cout << "是回文数" << endl;
} else {
    cout << "不是回文数" << endl;
}
```

**问题3：数字各位和**
```cpp
int n;
cin >> n;

int sum = 0;
while (n > 0) {
    sum += n % 10;
    n /= 10;
}

cout << sum << endl;
```

#### 5.2 算法应用

**辗转相除法（最大公约数）**：
```cpp
int gcd(int a, int b) {
    while (b != 0) {
        int temp = a % b;
        a = b;
        b = temp;
    }
    return a;
}
```

**猜数游戏**：
```cpp
#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int main() {
    srand(time(0));
    int answer = rand() % 100 + 1;
    int guess;
    int count = 0;

    do {
        cout << "猜一个1-100的数字：";
        cin >> guess;
        count++;

        if (guess > answer) {
            cout << "太大了" << endl;
        } else if (guess < answer) {
            cout << "太小了" << endl;
        } else {
            cout << "猜对了！用了" << count << "次" << endl;
        }
    } while (guess != answer);

    return 0;
}
```

---

## 重点与难点

### 重点内容

1. **while循环的使用**
   - 语法结构
   - 执行流程
   - 适用场景

2. **do-while循环**
   - 先执行后判断
   - 至少执行一次
   - 典型应用

3. **break和continue**
   - 作用和区别
   - 使用场景
   - 注意事项

4. **循环选择**
   - 三种循环的对比
   - 根据场景选择
   - 相互转换

### 难点分析

#### 难点1：while循环的条件设置

**问题**：不知道如何设置循环条件

**突破方法**：
1. 明确循环的目的
2. 确定退出条件
3. 考虑边界情况

#### 难点2：避免死循环

**常见错误**：
```cpp
// 忘记更新
int i = 1;
while (i <= 10) {
    cout << i << endl;
    // 忘记 i++
}

// 条件永远为真
while (1 > 0) {
    cout << "死循环" << endl;
}
```

**解决方法**：
1. 确保有更新语句
2. 检查退出条件
3. 设置最大循环次数

---

## 课后习题

### 洛谷 P1089：津津的储蓄计划
**链接**：https://www.luogu.com.cn/problem/P1089

### 洛谷 P1420：最长连号
**链接**：https://www.luogu.com.cn/problem/P1420

### 洛谷 P1980：计数问题
**链接**：https://www.luogu.com.cn/problem/P1980

---

**课程文档版本**：v1.0
**最后更新时间**：2025-11-16
**文档作者**：CSP-J教学组
