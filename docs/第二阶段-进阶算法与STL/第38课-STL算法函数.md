# 第37课：STL算法函数

## 课程信息
- 课时：1课时
- 难度：中等
- 类型：STL算法
- 目标：掌握常用STL算法函数

## 教学目标
1. 掌握sort排序函数
2. 掌握二分查找函数
3. 掌握排列组合函数
4. 掌握数值算法
5. 了解函数对象和lambda
6. 提高代码效率

## 知识点清单
- sort、stable_sort
- lower_bound、upper_bound、binary_search
- next_permutation、prev_permutation
- reverse、rotate
- accumulate、partial_sum
- min/max相关函数
- lambda表达式

---

## 一、排序算法

### 1.1 sort排序

```cpp
#include <algorithm>
#include <vector>
using namespace std;

vector<int> v = {3, 1, 4, 1, 5, 9, 2, 6};

// 升序排序
sort(v.begin(), v.end());

// 降序排序
sort(v.begin(), v.end(), greater<int>());

// 自定义比较（lambda）
sort(v.begin(), v.end(), [](int a, int b) {
    return a > b;  // 降序
});

// 部分排序
sort(v.begin(), v.begin() + 3);  // 只排前3个元素

// 数组排序
int arr[] = {3, 1, 4, 1, 5};
sort(arr, arr + 5);
```

### 1.2 stable_sort稳定排序

```cpp
struct Student {
    string name;
    int score;
};

vector<Student> students = {
    {"Alice", 90},
    {"Bob", 85},
    {"Charlie", 90}
};

// 稳定排序：相同分数保持原顺序
stable_sort(students.begin(), students.end(),
    [](Student& a, Student& b) {
        return a.score > b.score;
    });
```

### 1.3 partial_sort部分排序

```cpp
vector<int> v = {3, 1, 4, 1, 5, 9, 2, 6};

// 前3个元素有序，其余无序
partial_sort(v.begin(), v.begin() + 3, v.end());
// 结果: {1, 1, 2, ...}
```

---

## 二、二分查找

### 2.1 binary_search

```cpp
vector<int> v = {1, 2, 3, 4, 5, 6, 7};

// 查找元素是否存在（需要有序）
if (binary_search(v.begin(), v.end(), 5)) {
    cout << "找到5" << endl;
}
```

### 2.2 lower_bound和upper_bound

```cpp
vector<int> v = {1, 2, 2, 2, 3, 4, 5};

// lower_bound：第一个 >= x 的位置
auto it1 = lower_bound(v.begin(), v.end(), 2);
cout << it1 - v.begin() << endl;  // 1

// upper_bound：第一个 > x 的位置
auto it2 = upper_bound(v.begin(), v.end(), 2);
cout << it2 - v.begin() << endl;  // 4

// 统计2出现的次数
int count = upper_bound(v.begin(), v.end(), 2) -
            lower_bound(v.begin(), v.end(), 2);
cout << count << endl;  // 3
```

### 2.3 equal_range

```cpp
vector<int> v = {1, 2, 2, 2, 3, 4, 5};

// 返回[lower_bound, upper_bound)
auto range = equal_range(v.begin(), v.end(), 2);
cout << "2出现" << range.second - range.first << "次" << endl;
```

---

## 三、排列组合

### 3.1 next_permutation

```cpp
vector<int> v = {1, 2, 3};

// 生成所有排列
do {
    for (int x : v) cout << x << " ";
    cout << endl;
} while (next_permutation(v.begin(), v.end()));

// 输出：
// 1 2 3
// 1 3 2
// 2 1 3
// 2 3 1
// 3 1 2
// 3 2 1
```

### 3.2 prev_permutation

```cpp
vector<int> v = {3, 2, 1};

// 生成前一个排列
do {
    for (int x : v) cout << x << " ";
    cout << endl;
} while (prev_permutation(v.begin(), v.end()));
```

---

## 四、序列操作

### 4.1 reverse反转

```cpp
vector<int> v = {1, 2, 3, 4, 5};

// 反转整个vector
reverse(v.begin(), v.end());
// 结果: {5, 4, 3, 2, 1}

// 反转部分
reverse(v.begin(), v.begin() + 3);
// 结果: {3, 4, 5, 2, 1}
```

### 4.2 rotate旋转

```cpp
vector<int> v = {1, 2, 3, 4, 5};

// 旋转：将[first, middle)移到end之前
rotate(v.begin(), v.begin() + 2, v.end());
// 结果: {3, 4, 5, 1, 2}
```

### 4.3 unique去重

```cpp
vector<int> v = {1, 1, 2, 2, 3, 3};

// unique只能去除相邻重复，需先排序
auto last = unique(v.begin(), v.end());
v.erase(last, v.end());
// 结果: {1, 2, 3}

// 或者一行写法
v.erase(unique(v.begin(), v.end()), v.end());
```

---

## 五、查找算法

### 5.1 find查找

```cpp
vector<int> v = {1, 2, 3, 4, 5};

auto it = find(v.begin(), v.end(), 3);
if (it != v.end()) {
    cout << "找到3，位置: " << it - v.begin() << endl;
}
```

### 5.2 find_if条件查找

```cpp
vector<int> v = {1, 2, 3, 4, 5};

// 查找第一个偶数
auto it = find_if(v.begin(), v.end(), [](int x) {
    return x % 2 == 0;
});

if (it != v.end()) {
    cout << "第一个偶数: " << *it << endl;  // 2
}
```

### 5.3 count统计

```cpp
vector<int> v = {1, 2, 2, 3, 2, 4};

// 统计2出现的次数
int cnt = count(v.begin(), v.end(), 2);
cout << cnt << endl;  // 3

// 统计偶数的个数
int evenCnt = count_if(v.begin(), v.end(), [](int x) {
    return x % 2 == 0;
});
cout << evenCnt << endl;  // 4
```

---

## 六、数值算法

### 6.1 accumulate求和

```cpp
#include <numeric>

vector<int> v = {1, 2, 3, 4, 5};

// 求和
int sum = accumulate(v.begin(), v.end(), 0);
cout << sum << endl;  // 15

// 求积
int product = accumulate(v.begin(), v.end(), 1, multiplies<int>());
cout << product << endl;  // 120

// 自定义操作
int result = accumulate(v.begin(), v.end(), 0, [](int a, int b) {
    return a + b * b;  // 平方和
});
```

### 6.2 partial_sum前缀和

```cpp
#include <numeric>

vector<int> v = {1, 2, 3, 4, 5};
vector<int> result(v.size());

// 计算前缀和
partial_sum(v.begin(), v.end(), result.begin());
// result: {1, 3, 6, 10, 15}
```

### 6.3 iota生成序列

```cpp
#include <numeric>

vector<int> v(10);

// 生成0-9的序列
iota(v.begin(), v.end(), 0);
// v: {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
```

---

## 七、min/max算法

### 7.1 min/max

```cpp
// 两个数的最值
int a = 3, b = 5;
cout << min(a, b) << endl;  // 3
cout << max(a, b) << endl;  // 5

// 多个数的最值（C++11）
cout << min({1, 3, 5, 2, 4}) << endl;  // 1
cout << max({1, 3, 5, 2, 4}) << endl;  // 5
```

### 7.2 min_element/max_element

```cpp
vector<int> v = {3, 1, 4, 1, 5, 9};

// 最小元素的迭代器
auto minIt = min_element(v.begin(), v.end());
cout << "最小值: " << *minIt << endl;
cout << "位置: " << minIt - v.begin() << endl;

// 最大元素
auto maxIt = max_element(v.begin(), v.end());
cout << "最大值: " << *maxIt << endl;
```

### 7.3 minmax_element

```cpp
vector<int> v = {3, 1, 4, 1, 5, 9};

// 同时获取最小和最大值
auto [minIt, maxIt] = minmax_element(v.begin(), v.end());
cout << "最小值: " << *minIt << endl;
cout << "最大值: " << *maxIt << endl;
```

---

## 八、其他常用算法

### 8.1 fill填充

```cpp
vector<int> v(10);

// 填充为5
fill(v.begin(), v.end(), 5);

// 填充前5个为10
fill(v.begin(), v.begin() + 5, 10);
```

### 8.2 copy复制

```cpp
vector<int> v1 = {1, 2, 3, 4, 5};
vector<int> v2(5);

// 复制v1到v2
copy(v1.begin(), v1.end(), v2.begin());
```

### 8.3 replace替换

```cpp
vector<int> v = {1, 2, 3, 2, 5};

// 将所有2替换为10
replace(v.begin(), v.end(), 2, 10);
// 结果: {1, 10, 3, 10, 5}

// 条件替换
replace_if(v.begin(), v.end(),
    [](int x) { return x % 2 == 0; },  // 条件：偶数
    0);  // 替换为0
```

---

## 九、lambda表达式

### 9.1 基本语法

```cpp
// 基本形式
auto lambda = [](int x) {
    return x * 2;
};
cout << lambda(5) << endl;  // 10

// 捕获变量
int factor = 3;
auto multiply = [factor](int x) {
    return x * factor;
};
cout << multiply(5) << endl;  // 15

// 引用捕获
int count = 0;
auto counter = [&count]() {
    count++;
};
counter();
cout << count << endl;  // 1
```

### 9.2 lambda在算法中的应用

```cpp
vector<int> v = {1, 2, 3, 4, 5};

// 排序
sort(v.begin(), v.end(), [](int a, int b) {
    return a > b;
});

// 查找
auto it = find_if(v.begin(), v.end(), [](int x) {
    return x > 3;
});

// 统计
int cnt = count_if(v.begin(), v.end(), [](int x) {
    return x % 2 == 0;
});
```

---

## 十、实战应用

### 10.1 例题：下一个排列

```cpp
// LeetCode 31
void nextPermutation(vector<int>& nums) {
    next_permutation(nums.begin(), nums.end());
}
```

### 10.2 例题：第K个排列

```cpp
// LeetCode 60 - 使用next_permutation
string getPermutation(int n, int k) {
    string s;
    for (int i = 1; i <= n; i++) {
        s += to_string(i);
    }

    for (int i = 1; i < k; i++) {
        next_permutation(s.begin(), s.end());
    }

    return s;
}
```

---

## 十一、课堂练习

### 练习1：排序练习
对结构体数组进行多关键字排序。

### 练习2：二分查找练习
在有序数组中进行各种二分查找。

### 练习3：排列生成
生成n个数的所有排列。

---

## 十二、作业

### 基础题
1. 使用sort对数组排序
2. 使用binary_search查找元素
3. 使用next_permutation生成排列

### 进阶题
1. 下一个排列（LeetCode 31）
2. 全排列（LeetCode 46）
3. 有效的字母异位词（LeetCode 242）

### 挑战题
1. 第K个排列（LeetCode 60）
2. 旋转数组（LeetCode 189）
3. 移除元素（LeetCode 27）

---

**下节预告：** 第33课将学习string高级操作。
