# 第34课：STL简介与vector

## 课程信息
- 课时：2课时
- 难度：基础
- 类型：STL容器
- 目标：掌握STL基础和vector使用

## 教学目标
1. 理解STL的概念和作用
2. 掌握vector的基本操作
3. 理解动态数组的原理
4. 掌握vector的常用方法
5. 了解vector的时间复杂度
6. 能够灵活使用vector解决问题

## 知识点清单
- STL概述
- vector声明与初始化
- vector元素访问
- vector修改操作
- vector遍历方法
- vector常用算法
- 二维vector

---

## 一、STL概述

### 1.1 什么是STL

**STL（Standard Template Library）**标准模板库：
- C++标准库的核心部分
- 提供常用数据结构和算法
- 基于模板实现，类型安全
- 高效、可靠、易用

### 1.2 STL组成部分

1. **容器（Containers）**：存储数据的数据结构
   - 序列容器：vector, deque, list
   - 关联容器：set, map, multiset, multimap
   - 容器适配器：stack, queue, priority_queue

2. **迭代器（Iterators）**：访问容器元素的接口
3. **算法（Algorithms）**：处理数据的函数
4. **函数对象（Functors）**：重载了()运算符的类

### 1.3 为什么使用STL

```cpp
// 不使用STL
int arr[1000];
int size = 0;

void addElement(int x) {
    arr[size++] = x;
}

// 使用STL
vector<int> vec;
vec.push_back(x);  // 简单、安全、自动扩容
```

---

## 二、vector基础

### 2.1 vector声明

```cpp
#include <vector>
using namespace std;

// 声明空vector
vector<int> v1;

// 声明指定大小的vector
vector<int> v2(10);  // 10个元素，默认值0

// 声明指定大小和初值的vector
vector<int> v3(10, 5);  // 10个元素，每个值为5

// 使用初始化列表
vector<int> v4 = {1, 2, 3, 4, 5};
vector<int> v5{1, 2, 3, 4, 5};

// 从数组初始化
int arr[] = {1, 2, 3, 4, 5};
vector<int> v6(arr, arr + 5);

// 复制构造
vector<int> v7(v4);
vector<int> v8 = v4;
```

### 2.2 vector基本操作

```cpp
vector<int> vec;

// 添加元素
vec.push_back(10);  // 尾部添加

// 访问元素
cout << vec[0] << endl;      // 下标访问（不检查边界）
cout << vec.at(0) << endl;   // at访问（检查边界）
cout << vec.front() << endl; // 第一个元素
cout << vec.back() << endl;  // 最后一个元素

// 大小
cout << vec.size() << endl;      // 元素个数
cout << vec.capacity() << endl;  // 容量
cout << vec.empty() << endl;     // 是否为空

// 删除元素
vec.pop_back();  // 删除最后一个元素
vec.clear();     // 清空所有元素
```

---

## 三、vector常用方法

### 3.1 修改操作

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// 在指定位置插入
vec.insert(vec.begin() + 2, 10);  // 在索引2处插入10
// 结果: {1, 2, 10, 3, 4, 5}

// 在指定位置删除
vec.erase(vec.begin() + 2);  // 删除索引2的元素
// 结果: {1, 2, 3, 4, 5}

// 删除区间
vec.erase(vec.begin() + 1, vec.begin() + 3);  // 删除[1, 3)
// 结果: {1, 4, 5}

// 修改大小
vec.resize(10);      // 调整为10个元素
vec.resize(10, 5);   // 调整为10个元素，新元素值为5

// 交换
vector<int> v2 = {10, 20, 30};
vec.swap(v2);  // 交换vec和v2的内容
```

### 3.2 遍历方法

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// 方法1：下标遍历
for (int i = 0; i < vec.size(); i++) {
    cout << vec[i] << " ";
}

// 方法2：迭代器遍历
for (vector<int>::iterator it = vec.begin(); it != vec.end(); it++) {
    cout << *it << " ";
}

// 方法3：auto关键字
for (auto it = vec.begin(); it != vec.end(); it++) {
    cout << *it << " ";
}

// 方法4：范围for循环（推荐）
for (int x : vec) {
    cout << x << " ";
}

// 方法5：引用遍历（可修改元素）
for (int& x : vec) {
    x *= 2;  // 元素翻倍
}
```

### 3.3 查找操作

```cpp
#include <algorithm>

vector<int> vec = {1, 3, 5, 7, 9};

// find查找
auto it = find(vec.begin(), vec.end(), 5);
if (it != vec.end()) {
    cout << "找到了，位置: " << it - vec.begin() << endl;
}

// count统计
int cnt = count(vec.begin(), vec.end(), 5);
cout << "5出现了" << cnt << "次" << endl;

// binary_search（需要有序）
bool found = binary_search(vec.begin(), vec.end(), 5);
```

#### 查找所有位置（vector版本）

使用vector可以更方便地返回所有匹配位置：

```cpp
#include <iostream>
#include <vector>
using namespace std;

// 查找目标值的所有位置
vector<int> findAll(int arr[], int n, int target) {
    vector<int> positions;  // 存储所有位置

    for (int i = 0; i < n; i++) {
        if (arr[i] == target) {
            positions.push_back(i);  // 记录位置
        }
    }

    return positions;
}

int main() {
    int n, target;
    cin >> n >> target;

    int arr[n];
    for (int i = 0; i < n; i++) {
        cin >> arr[i];
    }

    vector<int> positions = findAll(arr, n, target);

    if (positions.empty()) {
        cout << "没找到" << endl;
    } else {
        cout << "找到" << positions.size() << "个，位置：";
        for (int pos : positions) {
            cout << pos << " ";
        }
        cout << endl;
    }

    return 0;
}
```

**输入示例**：
```
10 5
1 5 3 5 7 5 9 2 4 5
```

**输出示例**：
```
找到4个，位置：1 3 5 9
```

**对比数组版本的优势**：
- 不需要提前知道有多少个匹配
- 自动管理内存，不会越界
- 可以直接返回结果，代码更简洁
- 使用`empty()`、`size()`等方法更方便

---

## 四、vector进阶操作

### 4.1 排序

```cpp
#include <algorithm>

vector<int> vec = {3, 1, 4, 1, 5, 9, 2, 6};

// 升序排序
sort(vec.begin(), vec.end());

// 降序排序
sort(vec.begin(), vec.end(), greater<int>());

// 自定义排序
sort(vec.begin(), vec.end(), [](int a, int b) {
    return a > b;  // 降序
});

// 部分排序
sort(vec.begin(), vec.begin() + 3);  // 只排序前3个元素
```

### 4.2 反转

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// 反转整个vector
reverse(vec.begin(), vec.end());
// 结果: {5, 4, 3, 2, 1}

// 反转部分
reverse(vec.begin(), vec.begin() + 3);
// 结果: {3, 4, 5, 2, 1}
```

### 4.3 去重

```cpp
vector<int> vec = {1, 2, 2, 3, 3, 3, 4, 5};

// unique只能去除相邻重复元素，需要先排序
sort(vec.begin(), vec.end());
auto last = unique(vec.begin(), vec.end());
vec.erase(last, vec.end());

// 或者一行写法
vec.erase(unique(vec.begin(), vec.end()), vec.end());
```

---

## 五、二维vector

### 5.1 声明与初始化

```cpp
// 声明二维vector
vector<vector<int>> matrix;

// 声明m行n列的二维vector
int m = 3, n = 4;
vector<vector<int>> matrix2(m, vector<int>(n));

// 声明并初始化
vector<vector<int>> matrix3(m, vector<int>(n, 0));

// 使用初始化列表
vector<vector<int>> matrix4 = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};
```

### 5.2 访问与修改

```cpp
vector<vector<int>> matrix(3, vector<int>(4, 0));

// 访问元素
cout << matrix[1][2] << endl;

// 修改元素
matrix[1][2] = 10;

// 添加一行
matrix.push_back({1, 2, 3, 4});

// 获取行数和列数
int rows = matrix.size();
int cols = matrix[0].size();

// 遍历二维vector
for (int i = 0; i < matrix.size(); i++) {
    for (int j = 0; j < matrix[i].size(); j++) {
        cout << matrix[i][j] << " ";
    }
    cout << endl;
}

// 范围for遍历
for (auto& row : matrix) {
    for (int val : row) {
        cout << val << " ";
    }
    cout << endl;
}
```

---

## 六、vector性能分析

### 6.1 时间复杂度

| 操作 | 时间复杂度 |
|------|-----------|
| 访问元素 vec[i] | O(1) |
| 尾部添加 push_back | O(1) 均摊 |
| 尾部删除 pop_back | O(1) |
| 插入 insert | O(n) |
| 删除 erase | O(n) |
| 查找 find | O(n) |
| 排序 sort | O(n log n) |

### 6.2 capacity vs size

```cpp
vector<int> vec;
cout << "size: " << vec.size() << endl;          // 0
cout << "capacity: " << vec.capacity() << endl;  // 0

vec.push_back(1);
cout << "size: " << vec.size() << endl;          // 1
cout << "capacity: " << vec.capacity() << endl;  // 1

vec.push_back(2);
cout << "size: " << vec.size() << endl;          // 2
cout << "capacity: " << vec.capacity() << endl;  // 2

vec.push_back(3);
cout << "size: " << vec.size() << endl;          // 3
cout << "capacity: " << vec.capacity() << endl;  // 4（扩容）
```

### 6.3 reserve预分配

```cpp
vector<int> vec;
vec.reserve(1000);  // 预分配1000个元素的空间

// 避免多次扩容，提高效率
for (int i = 0; i < 1000; i++) {
    vec.push_back(i);
}
```

---

## 七、实战应用

### 7.1 例题：移除元素

```cpp
// LeetCode 27
int removeElement(vector<int>& nums, int val) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != val) {
            nums[slow++] = nums[fast];
        }
    }
    return slow;
}
```

### 7.2 例题：合并两个有序数组

```cpp
// LeetCode 88
void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
    int i = m - 1, j = n - 1, k = m + n - 1;

    while (i >= 0 && j >= 0) {
        if (nums1[i] > nums2[j]) {
            nums1[k--] = nums1[i--];
        } else {
            nums1[k--] = nums2[j--];
        }
    }

    while (j >= 0) {
        nums1[k--] = nums2[j--];
    }
}
```

### 7.3 例题：旋转数组

```cpp
// LeetCode 189
void rotate(vector<int>& nums, int k) {
    k %= nums.size();
    reverse(nums.begin(), nums.end());
    reverse(nums.begin(), nums.begin() + k);
    reverse(nums.begin() + k, nums.end());
}
```

---

## 八、课堂练习

### 练习1：实现动态数组
不使用vector，实现基本的动态数组功能。

### 练习2：vector排序
对vector进行多种方式的排序。

### 练习3：二维数组操作
创建并操作一个m×n的矩阵。

---

## 九、作业

### 基础题
1. 删除排序数组中的重复项（LeetCode 26）
2. 移除元素（LeetCode 27）
3. 合并两个有序数组（LeetCode 88）

### 进阶题
1. 旋转数组（LeetCode 189）
2. 多数元素（LeetCode 169）
3. 除自身以外数组的乘积（LeetCode 238）

### 挑战题
1. 螺旋矩阵（LeetCode 54）
2. 螺旋矩阵II（LeetCode 59）
3. 杨辉三角（LeetCode 118）

---

## 十、参考资源

1. C++ Reference - vector
2. LeetCode vector标签
3. 《C++ Primer》第3章

---

## 课后思考

1. vector的扩容机制是怎样的？
2. vector和数组的区别是什么？
3. 什么时候使用reserve？
4. 二维vector和二维数组的区别？

---

**下节预告：** 第30课将学习set与map，掌握C++中的关联容器。
