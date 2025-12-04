# 第07课：循环结构（while与do-while） - 笔记

---

## 一、核心概念

### 1. while循环
先判断条件，再执行循环体

### 2. do-while循环
先执行循环体，再判断条件

### 3. break语句
立即跳出循环

### 4. continue语句
跳过当前迭代，继续下一次

---

## 二、while循环详解

### 基本语法
```cpp
while (条件) {
    循环体;
}
```

### 执行流程
1. 判断条件表达式
2. 如果为真，执行循环体，回到步骤1
3. 如果为假，跳出循环

### 特点
- **先判断后执行**：条件为假时可能一次都不执行
- **适合未知循环次数**：根据条件动态循环

### 示例
```cpp
int i = 1;
while (i <= 10) {
    cout << i << " ";
    i++;  // 必须更新！
}
// 输出：1 2 3 4 5 6 7 8 9 10
```

### 注意
**必须在循环体中更新变量，否则无限循环！**

---

## 三、do-while循环详解

### 基本语法
```cpp
do {
    循环体;
} while (条件);
```

**注意：** while后面有分号

### 执行流程
1. 执行循环体
2. 判断条件表达式
3. 如果为真，回到步骤1
4. 如果为假，跳出循环

### 特点
- **先执行后判断**：至少执行一次
- **循环体内更新**：必须更新循环条件

### 示例
```cpp
int i = 1;
do {
    cout << i << " ";
    i++;
} while (i <= 10);
// 输出：1 2 3 4 5 6 7 8 9 10
```

### 应用场景
- 菜单系统（至少显示一次菜单）
- 数据输入验证（至少输入一次）
- 游戏循环（至少进行一轮）

---

## 四、三种循环对比

### 何时使用各种循环

#### for循环
```cpp
for (int i = 1; i <= 10; i++) { }
```
- 循环次数已知
- 需要精确控制初始化、条件、更新
- 代码最紧凑

#### while循环
```cpp
int i = 1;
while (i <= 10) {
    i++;
}
```
- 循环次数未知
- 条件由运行时数据决定
- 更灵活

#### do-while循环
```cpp
do {
    // 循环体
} while (条件);
```
- 必须至少执行一次
- 用于验证输入或菜单系统
- 比较少用

### 对比表

| 特征 | for | while | do-while |
|------|-----|-------|----------|
| 初始化位置 | 循环头 | 循环外 | 循环外 |
| 判断时机 | 先判断 | 先判断 | 后判断 |
| 最少执行次数 | 0次 | 0次 | 1次 |
| 适用场景 | 循环次数知 | 循环次数未知 | 至少一次 |

---

## 五、break语句

### 作用
立即跳出循环（只针对最内层循环）

### 示例
```cpp
for (int i = 1; i <= 100; i++) {
    if (i == 50) {
        break;  // 直接跳出for循环
    }
    cout << i << " ";
}
// 输出：1 2 ... 49
```

### 应用场景
- 找到目标数据，立即停止搜索
- 输入错误，需要退出
- 满足某个条件，停止执行

### 在嵌套循环中
```cpp
for (int i = 0; i < 10; i++) {
    for (int j = 0; j < 10; j++) {
        if (j == 5) {
            break;  // 只跳出内层循环
        }
        cout << j << " ";
    }
}
```

---

## 六、continue语句

### 作用
跳过当前迭代中的剩余代码，继续下一次循环

### 示例
```cpp
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) {
        continue;  // 跳过偶数
    }
    cout << i << " ";
}
// 输出：1 3 5 7 9
```

### 应用场景
- 跳过某些不符合条件的数据
- 只处理符合要求的元素
- 优化循环逻辑

### 与break的区别
```cpp
// break：跳出整个循环
for (int i = 1; i <= 5; i++) {
    if (i == 3) break;
    cout << i << " ";  // 输出：1 2
}

// continue：跳过当前迭代
for (int i = 1; i <= 5; i++) {
    if (i == 3) continue;
    cout << i << " ";  // 输出：1 2 4 5
}
```

---

## 七、无限循环

### 有意的无限循环
```cpp
while (true) {
    cout << "输入一个数（0退出）：";
    int n;
    cin >> n;
    if (n == 0) {
        break;  // 跳出循环
    }
    cout << "你输入的是：" << n << endl;
}
```

### 用途
- 游戏主循环
- 菜单系统
- 交互式程序
- 服务器应用

---

## 八、常见错误

### 错误1：while忘记更新变量
```cpp
int i = 1;
while (i <= 10) {
    cout << i << endl;
    // 没有i++，无限循环！
}
```

### 错误2：do-while缺少分号
```cpp
do {
    cout << i << endl;
} while (i < 10)  // ❌ 缺少分号！
```

### 错误3：条件逻辑错误
```cpp
while (x != 0) { }  // 如果x初始为0，一次不执行
while (x >= 0) { }  // 注意避免无限循环
```

### 错误4：break只影响最内层循环
```cpp
for (int i = 0; i < 10; i++) {
    for (int j = 0; j < 10; j++) {
        if (j == 5) break;  // 只跳出内层for
    }
    // 外层for继续执行
}
```

---

## 九、示例程序

### 程序1：动态求和
```cpp
#include <iostream>
using namespace std;

int main() {
    int sum = 0;
    int n;

    cout << "输入数字，按0停止" << endl;
    while (true) {
        cin >> n;
        if (n == 0) break;
        sum += n;
    }

    cout << "总和：" << sum << endl;
    return 0;
}
```

### 程序2：输入验证
```cpp
#include <iostream>
using namespace std;

int main() {
    int id;

    do {
        cout << "请输入学号（1-50）：";
        cin >> id;
        if (id < 1 || id > 50) {
            cout << "无效，请重新输入" << endl;
        }
    } while (id < 1 || id > 50);

    cout << "学号已保存：" << id << endl;
    return 0;
}
```

### 程序3：菜单系统
```cpp
#include <iostream>
using namespace std;

int main() {
    int choice;

    do {
        cout << "=== 菜单 ===" << endl;
        cout << "1. 新游戏" << endl;
        cout << "2. 继续" << endl;
        cout << "3. 退出" << endl;
        cin >> choice;

        switch (choice) {
            case 1: cout << "开始新游戏" << endl; break;
            case 2: cout << "继续游戏" << endl; break;
            case 3: cout << "再见！" << endl; break;
            default: cout << "无效选择" << endl;
        }
    } while (choice != 3);

    return 0;
}
```

---

## 十、重点记忆

| 知识点 | 内容 |
|--------|------|
| while | 先判断后执行 |
| do-while | 先执行后判断 |
| break | 跳出循环 |
| continue | 跳过本次迭代 |
| 无限循环 | while(true) 或 for(;;) |
| 循环变量 | 必须在循环体更新 |

---

## 十一、课后作业

### 必做题
1. **动态求和**
   - 输入数字，按0停止，计算所有输入数的和
   - 知识点：while循环、break语句

2. **输入验证**
   - 使用do-while实现输入范围检查
   - 知识点：do-while循环

3. **奇偶分离**
   - 输出1-100中的所有奇数
   - 知识点：continue语句

### 选做题
4. **菜单系统**
   - 设计一个简单的菜单循环
   - 知识点：do-while + switch
