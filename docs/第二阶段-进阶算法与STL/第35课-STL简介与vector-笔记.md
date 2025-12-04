# 第35课：STL简介与vector - 学习笔记

## 核心概念

### 1. STL概述

**STL（Standard Template Library）标准模板库**是C++标准库的核心部分，提供了常用的数据结构和算法。

**STL的四大组成部分：**
1. **容器（Containers）**：存储数据的数据结构
   - 序列容器：vector, deque, list
   - 关联容器：set, map, multiset, multimap
   - 容器适配器：stack, queue, priority_queue

2. **迭代器（Iterators）**：访问容器元素的接口

3. **算法（Algorithms）**：处理数据的函数（排序、查找等）

4. **函数对象（Functors）**：重载了()运算符的类

### 2. vector基础

**vector是动态数组**，与普通数组相比：
- 可以动态扩容，不需要提前指定大小
- 提供丰富的成员函数
- 自动管理内存
- 支持随机访问（下标访问）

**vector的特点：**
- 底层实现：动态数组
- 内存连续存储
- 尾部插入删除O(1)
- 中间插入删除O(n)
- 随机访问O(1)

### 3. capacity vs size

- **size()**：当前元素个数
- **capacity()**：当前分配的容量
- **扩容机制**：当size达到capacity时，vector会自动扩容（通常是1.5倍或2倍）

## 关键代码示例

### 1. vector声明与初始化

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
```

### 2. vector基本操作

```cpp
vector<int> vec;

// 添加元素
vec.push_back(10);  // 尾部添加

// 访问元素
cout << vec[0] << endl;      // 下标访问（不检查边界）
cout << vec.at(0) << endl;   // at访问（检查边界）
cout << vec.front() << endl; // 第一个元素
cout << vec.back() << endl;  // 最后一个元素

// 大小相关
cout << vec.size() << endl;      // 元素个数
cout << vec.capacity() << endl;  // 容量
cout << vec.empty() << endl;     // 是否为空

// 删除元素
vec.pop_back();  // 删除最后一个元素
vec.clear();     // 清空所有元素
```

### 3. vector修改操作

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// 在指定位置插入
vec.insert(vec.begin() + 2, 10);  // 在索引2处插入10

// 在指定位置删除
vec.erase(vec.begin() + 2);  // 删除索引2的元素

// 删除区间 [1, 3)
vec.erase(vec.begin() + 1, vec.begin() + 3);

// 修改大小
vec.resize(10);      // 调整为10个元素
vec.resize(10, 5);   // 调整为10个元素，新元素值为5

// 交换
vector<int> v2 = {10, 20, 30};
vec.swap(v2);  // 交换vec和v2的内容
```

### 4. vector遍历方法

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

### 5. vector查找和排序

```cpp
#include <algorithm>

vector<int> vec = {3, 1, 4, 1, 5, 9, 2, 6};

// find查找
auto it = find(vec.begin(), vec.end(), 5);
if (it != vec.end()) {
    cout << "找到了，位置: " << it - vec.begin() << endl;
}

// count统计
int cnt = count(vec.begin(), vec.end(), 1);
cout << "1出现了" << cnt << "次" << endl;

// 升序排序
sort(vec.begin(), vec.end());

// 降序排序
sort(vec.begin(), vec.end(), greater<int>());

// 反转
reverse(vec.begin(), vec.end());

// 去重（需要先排序）
sort(vec.begin(), vec.end());
vec.erase(unique(vec.begin(), vec.end()), vec.end());
```

### 6. 二维vector

```cpp
// 声明m行n列的二维vector
int m = 3, n = 4;
vector<vector<int>> matrix(m, vector<int>(n, 0));

// 使用初始化列表
vector<vector<int>> matrix2 = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 9}
};

// 访问和修改
cout << matrix2[1][2] << endl;  // 6
matrix2[1][2] = 10;

// 添加一行
matrix2.push_back({10, 11, 12});

// 遍历
for (int i = 0; i < matrix2.size(); i++) {
    for (int j = 0; j < matrix2[i].size(); j++) {
        cout << matrix2[i][j] << " ";
    }
    cout << endl;
}

// 范围for遍历
for (auto& row : matrix2) {
    for (int val : row) {
        cout << val << " ";
    }
    cout << endl;
}
```

## 常见错误

### 1. 下标越界

```cpp
vector<int> vec(5);
cout << vec[10] << endl;  // 错误：下标越界，未定义行为

// 解决方法：使用at()会抛出异常
try {
    cout << vec.at(10) << endl;
} catch (out_of_range& e) {
    cout << "下标越界" << endl;
}
```

### 2. 迭代器失效

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// 错误：删除元素后迭代器失效
for (auto it = vec.begin(); it != vec.end(); it++) {
    if (*it == 3) {
        vec.erase(it);  // 错误：it失效
    }
}

// 正确写法
for (auto it = vec.begin(); it != vec.end(); ) {
    if (*it == 3) {
        it = vec.erase(it);  // erase返回下一个有效迭代器
    } else {
        it++;
    }
}
```

### 3. reserve vs resize

```cpp
vector<int> vec;

// reserve只分配空间，不创建元素
vec.reserve(100);
cout << vec.size() << endl;  // 0
// vec[0] = 10;  // 错误：没有元素

// resize分配空间并创建元素
vec.resize(100);
cout << vec.size() << endl;  // 100
vec[0] = 10;  // 正确
```

### 4. 二维vector未初始化

```cpp
// 错误：未指定列数
vector<vector<int>> matrix(3);
// matrix[0][0] = 1;  // 错误：第0行是空的

// 正确：指定行数和列数
vector<vector<int>> matrix2(3, vector<int>(4, 0));
matrix2[0][0] = 1;  // 正确
```

## 示例程序

### 示例1：查找所有位置

```cpp
#include <iostream>
#include <vector>
using namespace std;

// 查找目标值的所有位置
vector<int> findAll(int arr[], int n, int target) {
    vector<int> positions;

    for (int i = 0; i < n; i++) {
        if (arr[i] == target) {
            positions.push_back(i);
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

### 示例2：移除元素（双指针）

```cpp
#include <iostream>
#include <vector>
using namespace std;

int removeElement(vector<int>& nums, int val) {
    int slow = 0;
    for (int fast = 0; fast < nums.size(); fast++) {
        if (nums[fast] != val) {
            nums[slow++] = nums[fast];
        }
    }
    return slow;
}

int main() {
    vector<int> nums = {3, 2, 2, 3, 4, 5};
    int val = 3;

    int newLength = removeElement(nums, val);

    cout << "新长度: " << newLength << endl;
    cout << "结果: ";
    for (int i = 0; i < newLength; i++) {
        cout << nums[i] << " ";
    }
    cout << endl;

    return 0;
}
```

### 示例3：合并两个有序数组

```cpp
#include <iostream>
#include <vector>
using namespace std;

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

int main() {
    vector<int> nums1 = {1, 2, 3, 0, 0, 0};
    vector<int> nums2 = {2, 5, 6};
    int m = 3, n = 3;

    merge(nums1, m, nums2, n);

    cout << "合并后: ";
    for (int num : nums1) {
        cout << num << " ";
    }
    cout << endl;

    return 0;
}
```

### 示例4：旋转数组

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

void rotate(vector<int>& nums, int k) {
    k %= nums.size();
    reverse(nums.begin(), nums.end());
    reverse(nums.begin(), nums.begin() + k);
    reverse(nums.begin() + k, nums.end());
}

int main() {
    vector<int> nums = {1, 2, 3, 4, 5, 6, 7};
    int k = 3;

    cout << "原数组: ";
    for (int num : nums) cout << num << " ";
    cout << endl;

    rotate(nums, k);

    cout << "旋转后: ";
    for (int num : nums) cout << num << " ";
    cout << endl;

    return 0;
}
```

### 示例5：螺旋矩阵遍历

```cpp
#include <iostream>
#include <vector>
using namespace std;

vector<int> spiralOrder(vector<vector<int>>& matrix) {
    vector<int> result;
    if (matrix.empty()) return result;

    int top = 0, bottom = matrix.size() - 1;
    int left = 0, right = matrix[0].size() - 1;

    while (top <= bottom && left <= right) {
        // 从左到右
        for (int i = left; i <= right; i++) {
            result.push_back(matrix[top][i]);
        }
        top++;

        // 从上到下
        for (int i = top; i <= bottom; i++) {
            result.push_back(matrix[i][right]);
        }
        right--;

        // 从右到左
        if (top <= bottom) {
            for (int i = right; i >= left; i--) {
                result.push_back(matrix[bottom][i]);
            }
            bottom--;
        }

        // 从下到上
        if (left <= right) {
            for (int i = bottom; i >= top; i--) {
                result.push_back(matrix[i][left]);
            }
            left++;
        }
    }

    return result;
}

int main() {
    vector<vector<int>> matrix = {
        {1, 2, 3},
        {4, 5, 6},
        {7, 8, 9}
    };

    vector<int> result = spiralOrder(matrix);

    cout << "螺旋顺序: ";
    for (int num : result) {
        cout << num << " ";
    }
    cout << endl;

    return 0;
}
```

## 课后作业

### 必做题

1. **删除排序数组中的重复项（LeetCode 26）**
   - 题目链接：https://leetcode.cn/problems/remove-duplicates-from-sorted-array/
   - 难度：简单
   - 知识点：双指针、原地修改

2. **移除元素（LeetCode 27）**
   - 题目链接：https://leetcode.cn/problems/remove-element/
   - 难度：简单
   - 知识点：双指针、原地修改

3. **合并两个有序数组（LeetCode 88）**
   - 题目链接：https://leetcode.cn/problems/merge-sorted-array/
   - 难度：简单
   - 知识点：双指针、从后向前合并

### 选做题

1. **旋转数组（LeetCode 189）**
   - 题目链接：https://leetcode.cn/problems/rotate-array/
   - 难度：中等
   - 知识点：数组反转、三次反转法

2. **多数元素（LeetCode 169）**
   - 题目链接：https://leetcode.cn/problems/majority-element/
   - 难度：简单
   - 知识点：摩尔投票算法

3. **除自身以外数组的乘积（LeetCode 238）**
   - 题目链接：https://leetcode.cn/problems/product-of-array-except-self/
   - 难度：中等
   - 知识点：前缀积、后缀积

### 挑战题

1. **螺旋矩阵（LeetCode 54）**
   - 题目链接：https://leetcode.cn/problems/spiral-matrix/
   - 难度：中等
   - 知识点：矩阵遍历、边界控制

2. **螺旋矩阵II（LeetCode 59）**
   - 题目链接：https://leetcode.cn/problems/spiral-matrix-ii/
   - 难度：中等
   - 知识点：矩阵生成、边界控制

3. **杨辉三角（LeetCode 118）**
   - 题目链接：https://leetcode.cn/problems/pascals-triangle/
   - 难度：简单
   - 知识点：二维vector、动态规划

## 重点记忆

### vector操作时间复杂度

| 操作 | 时间复杂度 | 说明 |
|------|-----------|------|
| `vec[i]` | O(1) | 随机访问 |
| `push_back()` | O(1) 均摊 | 尾部添加 |
| `pop_back()` | O(1) | 尾部删除 |
| `insert()` | O(n) | 中间插入 |
| `erase()` | O(n) | 中间删除 |
| `find()` | O(n) | 查找 |
| `sort()` | O(n log n) | 排序 |

### vector vs 数组

| 特性 | vector | 数组 |
|------|--------|------|
| 大小 | 动态 | 固定 |
| 内存管理 | 自动 | 手动 |
| 边界检查 | at()检查 | 不检查 |
| 函数 | 丰富 | 基础 |
| 适用场景 | 大小不确定 | 大小固定 |

### 常用成员函数总结

```cpp
// 容量相关
vec.size()          // 元素个数
vec.capacity()      // 容量
vec.empty()         // 是否为空
vec.resize(n)       // 调整大小
vec.reserve(n)      // 预分配空间
vec.clear()         // 清空

// 访问元素
vec[i]              // 下标访问
vec.at(i)           // 带检查的访问
vec.front()         // 第一个元素
vec.back()          // 最后一个元素

// 修改操作
vec.push_back(x)    // 尾部添加
vec.pop_back()      // 尾部删除
vec.insert(pos, x)  // 插入
vec.erase(pos)      // 删除
vec.swap(v2)        // 交换

// 迭代器
vec.begin()         // 起始迭代器
vec.end()           // 结束迭代器
vec.rbegin()        // 反向起始
vec.rend()          // 反向结束
```

### 性能优化建议

1. **预分配空间**：已知大小时使用`reserve()`
2. **尾部操作**：优先使用`push_back()`和`pop_back()`
3. **避免频繁插入删除**：中间插入删除效率低
4. **使用引用遍历**：避免拷贝大对象
5. **emplace_back优于push_back**：减少拷贝构造

---

**下节预告：** 第36课将学习set与map，掌握C++中的关联容器。
