# 第06课：循环结构（for循环） - 笔记

---

## 一、核心概念

### 1. 循环的作用
重复执行相同或相似的代码，减少重复编写

### 2. for循环的三要素
- 初始化：设置循环起始值
- 条件判断：判断何时继续循环
- 更新：每次循环变量如何改变

### 3. 累加与累乘
处理批量数据求和或求积的基本方法

---

## 二、for循环详解

### 基本语法
```cpp
for (初始化; 条件; 更新) {
    循环体;
}
```

### 执行流程
1. 执行初始化表达式（只执行一次）
2. 判断条件表达式
3. 如果为真，执行循环体和更新表达式，回到步骤2
4. 如果为假，跳出循环

### 示例：输出1到10
```cpp
for (int i = 1; i <= 10; i++) {
    cout << i << " ";
}
// 输出：1 2 3 4 5 6 7 8 9 10
```

---

## 三、累加模式

### 求和（初始值为0）
```cpp
int sum = 0;  // 初始化为0
for (int i = 1; i <= 100; i++) {
    sum += i;  // 每次加一个数
}
cout << sum << endl;  // 输出5050
```

### 求积（初始值为1）
```cpp
int product = 1;  // 初始化为1
for (int i = 1; i <= 5; i++) {
    product *= i;  // 每次乘一个数
}
cout << product << endl;  // 输出120（5的阶乘）
```

### 计数
```cpp
int count = 0;  // 初始化为0
for (int i = 1; i <= 100; i++) {
    if (i % 3 == 0) {
        count++;  // 每次加1
    }
}
cout << count << endl;  // 输出3的倍数个数
```

---

## 四、循环变量的三个作用

### 1. 控制循环次数
```cpp
for (int i = 1; i <= n; i++) {
    // 循环n次
}
```

### 2. 作为数据直接使用
```cpp
for (int i = 1; i <= 10; i++) {
    cout << i * 2 << endl;  // 输出2,4,6,...20
}
```

### 3. 作为数组下标
```cpp
for (int i = 0; i < 10; i++) {
    arr[i] = i + 1;  // 给数组赋值
}
```

---

## 五、for循环的变形

### 倒序循环
```cpp
for (int i = 10; i >= 1; i--) {
    cout << i << " ";
}
// 输出：10 9 8 7 6 5 4 3 2 1
```

### 步长不为1
```cpp
for (int i = 0; i <= 100; i += 10) {
    cout << i << " ";
}
// 输出：0 10 20 30 40 50 60 70 80 90 100
```

### 步长为负
```cpp
for (int i = 20; i > 0; i -= 2) {
    cout << i << " ";
}
// 输出：20 18 16 14 12 10 8 6 4 2
```

---

## 六、双重循环

### 基本语法
```cpp
for (int i = 1; i <= 行; i++) {
    for (int j = 1; j <= 列; j++) {
        // 循环体
    }
}
```

### 示例：打印3×3矩阵
```cpp
for (int i = 1; i <= 3; i++) {
    for (int j = 1; j <= 3; j++) {
        cout << i << " " << j << " ";
    }
    cout << endl;
}
```

### 打印乘法表
```cpp
for (int i = 1; i <= 9; i++) {
    for (int j = 1; j <= i; j++) {
        cout << i << "*" << j << "=" << (i*j) << " ";
    }
    cout << endl;
}
```

### 打印三角形
```cpp
// 正三角形
for (int i = 1; i <= 5; i++) {
    for (int j = 1; j <= i; j++) {
        cout << "*";
    }
    cout << endl;
}

// 倒三角
for (int i = 5; i >= 1; i--) {
    for (int j = 1; j <= i; j++) {
        cout << "*";
    }
    cout << endl;
}
```

---

## 七、常见错误

### 错误1：初始条件与判断条件不匹配
```cpp
for (int i = 1; i < 10; i++) {  // 是<不是<=
    // 会执行9次（1到9），少执行一次
}
```

### 错误2：忘记更新循环变量
```cpp
for (int i = 1; i <= 10; ) {  // 没有i++
    cout << i << endl;  // 无限循环！
}
```

### 错误3：累加初值不对
```cpp
int sum = 1;  // ❌ 应该是0
for (int i = 1; i <= 10; i++) {
    sum += i;  // 结果会多加1
}
```

### 错误4：累乘初值不对
```cpp
int product = 0;  // ❌ 应该是1
for (int i = 1; i <= 5; i++) {
    product *= i;  // 结果永远是0
}
```

### 错误5：循环变量作用域
```cpp
for (int i = 0; i < 10; i++) {
    // 循环体
}
cout << i << endl;  // ❌ 错误：i只在循环内存在
```

---

## 八、示例程序

### 程序1：求和
```cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;

    int sum = 0;
    for (int i = 1; i <= n; i++) {
        sum += i;
    }

    cout << sum << endl;
    return 0;
}
```

### 程序2：求阶乘
```cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;

    int product = 1;
    for (int i = 1; i <= n; i++) {
        product *= i;
    }

    cout << product << endl;
    return 0;
}
```

### 程序3：打印乘法表
```cpp
#include <iostream>
using namespace std;

int main() {
    for (int i = 1; i <= 9; i++) {
        for (int j = 1; j <= 9; j++) {
            printf("%d*%d=%d ", i, j, i*j);
        }
        cout << endl;
    }
    return 0;
}
```

---

## 九、重点记忆

| 知识点 | 内容 |
|--------|------|
| for语法 | for(初始化; 条件; 更新) |
| 累加初值 | 0 |
| 累乘初值 | 1 |
| i++ 位置 | 更新表达式 |
| i-- 位置 | 更新表达式 |
| 双重循环 | for内嵌for |
| 循环步长 | i += 步长 |

---

## 十、课后作业

### 必做题
1. **求和**
   - 计算1到100的和
   - 知识点：for循环、累加

2. **求阶乘**
   - 输入n，计算n!
   - 知识点：for循环、累乘

3. **打印图案**
   - 使用双重循环打印各种图案
   - 知识点：双重循环、控制变量
