# 第35课：set与map

## 课程信息
- 课时：2课时
- 难度：中等
- 类型：STL关联容器
- 目标：掌握set和map的使用

## 教学目标
1. 理解set的特点和用途
2. 掌握set的基本操作
3. 理解map的键值对存储
4. 掌握map的基本操作
5. 了解multiset和multimap
6. 掌握迭代器的使用

## 知识点清单
- set基本操作
- set查找与删除
- multiset允许重复
- map键值对操作
- map查找与遍历
- multimap多值映射
- 有序容器的原理

---

## 一、set基础

### 1.1 什么是set

**set**：有序集合，元素唯一且自动排序
- 基于红黑树实现
- 元素自动去重
- 元素自动排序（默认升序）
- 查找效率O(log n)

### 1.2 set声明与初始化

```cpp
#include <set>
using namespace std;

// 空set
set<int> s1;

// 使用初始化列表
set<int> s2 = {3, 1, 4, 1, 5, 9};  // 自动去重排序：{1, 3, 4, 5, 9}

// 从数组初始化
int arr[] = {3, 1, 4, 1, 5};
set<int> s3(arr, arr + 5);

// 降序set
set<int, greater<int>> s4 = {1, 3, 5, 7};  // {7, 5, 3, 1}
```

### 1.3 set基本操作

```cpp
set<int> s;

// 插入元素
s.insert(10);
s.insert(20);
s.insert(10);  // 重复元素不会插入

// 删除元素
s.erase(10);  // 删除值为10的元素

// 查找元素
if (s.find(20) != s.end()) {
    cout << "找到20" << endl;
}

// count（只能是0或1）
if (s.count(20)) {
    cout << "20存在" << endl;
}

// 大小
cout << s.size() << endl;

// 清空
s.clear();

// 判空
if (s.empty()) {
    cout << "set为空" << endl;
}
```

---

## 二、set进阶操作

### 2.1 迭代器遍历

```cpp
set<int> s = {1, 3, 5, 7, 9};

// 正向遍历
for (auto it = s.begin(); it != s.end(); it++) {
    cout << *it << " ";
}

// 范围for
for (int x : s) {
    cout << x << " ";
}

// 反向遍历
for (auto it = s.rbegin(); it != s.rend(); it++) {
    cout << *it << " ";
}
```

### 2.2 lower_bound和upper_bound

```cpp
set<int> s = {1, 3, 5, 7, 9};

// lower_bound：第一个 >= x 的元素
auto it1 = s.lower_bound(5);  // 指向5
auto it2 = s.lower_bound(6);  // 指向7

// upper_bound：第一个 > x 的元素
auto it3 = s.upper_bound(5);  // 指向7
auto it4 = s.upper_bound(6);  // 指向7

// 输出结果
if (it1 != s.end()) cout << *it1 << endl;  // 5
if (it2 != s.end()) cout << *it2 << endl;  // 7
```

### 2.3 区间操作

```cpp
set<int> s = {1, 3, 5, 7, 9};

// 删除区间 [3, 7)
s.erase(s.find(3), s.find(7));
// 结果: {1, 7, 9}

// 获取区间元素
auto it1 = s.lower_bound(3);
auto it2 = s.upper_bound(7);
for (auto it = it1; it != it2; it++) {
    cout << *it << " ";
}
```

---

## 三、multiset

### 3.1 multiset特点

**multiset**：允许重复元素的set
- 元素可以重复
- 自动排序
- 其他操作与set类似

```cpp
#include <set>

multiset<int> ms = {1, 2, 2, 3, 3, 3};

// 插入
ms.insert(2);  // 可以插入重复元素

// count统计个数
cout << ms.count(2) << endl;  // 输出: 3

// erase删除所有相同元素
ms.erase(2);  // 删除所有2

// 只删除一个元素
auto it = ms.find(3);
if (it != ms.end()) {
    ms.erase(it);  // 只删除一个3
}
```

### 3.2 multiset应用

```cpp
// 维护有序序列并支持重复
multiset<int> ms;

// 插入元素
ms.insert(5);
ms.insert(3);
ms.insert(7);
ms.insert(3);

// 获取最小值
cout << *ms.begin() << endl;

// 获取最大值
cout << *ms.rbegin() << endl;

// 删除最小值
ms.erase(ms.begin());

// 删除最大值
ms.erase(prev(ms.end()));
```

---

## 四、map基础

### 4.1 什么是map

**map**：键值对（key-value）的有序容器
- 键（key）唯一
- 按键自动排序
- 基于红黑树实现
- 查找效率O(log n)

### 4.2 map声明与初始化

```cpp
#include <map>
using namespace std;

// 空map
map<string, int> m1;

// 使用初始化列表
map<string, int> m2 = {
    {"apple", 3},
    {"banana", 2},
    {"orange", 5}
};

// 降序map（按key排序）
map<int, string, greater<int>> m3;
```

### 4.3 map基本操作

```cpp
map<string, int> m;

// 插入元素
m["apple"] = 3;
m["banana"] = 2;
m.insert({"orange", 5});
m.insert(make_pair("grape", 4));

// 访问元素
cout << m["apple"] << endl;  // 3

// 修改元素
m["apple"] = 10;

// 查找元素
if (m.find("apple") != m.end()) {
    cout << "找到apple" << endl;
}

// count（只能是0或1）
if (m.count("apple")) {
    cout << "apple存在" << endl;
}

// 删除元素
m.erase("apple");

// 大小
cout << m.size() << endl;

// 清空
m.clear();
```

---

## 五、map进阶操作

### 5.1 遍历map

```cpp
map<string, int> m = {
    {"apple", 3},
    {"banana", 2},
    {"orange", 5}
};

// 迭代器遍历
for (auto it = m.begin(); it != m.end(); it++) {
    cout << it->first << ": " << it->second << endl;
}

// 范围for（推荐）
for (auto& pair : m) {
    cout << pair.first << ": " << pair.second << endl;
}

// 结构化绑定（C++17）
for (auto& [key, value] : m) {
    cout << key << ": " << value << endl;
}
```

### 5.2 map的[]运算符

```cpp
map<string, int> m;

// []会自动创建不存在的键
cout << m["apple"] << endl;  // 输出0（默认值）
m["apple"] = 3;

// find不会创建键
auto it = m.find("banana");
if (it != m.end()) {
    cout << it->second << endl;
}

// 安全访问（不创建键）
if (m.count("banana")) {
    cout << m["banana"] << endl;
}
```

### 5.3 map统计应用

```cpp
// 统计字符串中每个字符出现的次数
string s = "hello world";
map<char, int> cnt;

for (char c : s) {
    cnt[c]++;
}

// 输出统计结果
for (auto& [ch, count] : cnt) {
    cout << ch << ": " << count << endl;
}
```

---

## 六、multimap

### 6.1 multimap特点

**multimap**：允许键重复的map
- 键可以重复
- 不能使用[]运算符
- 其他操作与map类似

```cpp
#include <map>

multimap<string, int> mm;

// 插入
mm.insert({"apple", 3});
mm.insert({"apple", 5});
mm.insert({"banana", 2});

// count统计某个键的个数
cout << mm.count("apple") << endl;  // 2

// equal_range获取某个键的所有元素
auto range = mm.equal_range("apple");
for (auto it = range.first; it != range.second; it++) {
    cout << it->second << " ";
}
```

---

## 七、实战应用

### 7.1 例题：两个数组的交集

```cpp
// LeetCode 349
vector<int> intersection(vector<int>& nums1, vector<int>& nums2) {
    set<int> s1(nums1.begin(), nums1.end());
    set<int> result;

    for (int num : nums2) {
        if (s1.count(num)) {
            result.insert(num);
        }
    }

    return vector<int>(result.begin(), result.end());
}
```

### 7.2 例题：有效的字母异位词

```cpp
// LeetCode 242
bool isAnagram(string s, string t) {
    if (s.length() != t.length()) return false;

    map<char, int> cnt;
    for (char c : s) cnt[c]++;
    for (char c : t) cnt[c]--;

    for (auto& [ch, count] : cnt) {
        if (count != 0) return false;
    }

    return true;
}
```

### 7.3 例题：两数之和

```cpp
// LeetCode 1
vector<int> twoSum(vector<int>& nums, int target) {
    map<int, int> m;  // {值, 索引}

    for (int i = 0; i < nums.size(); i++) {
        int complement = target - nums[i];
        if (m.count(complement)) {
            return {m[complement], i};
        }
        m[nums[i]] = i;
    }

    return {};
}
```

---

## 八、unordered_set和unordered_map

### 8.1 无序容器简介

**基于哈希表实现：**
- 元素无序
- 查找O(1)平均时间
- 不支持lower_bound/upper_bound

```cpp
#include <unordered_set>
#include <unordered_map>

unordered_set<int> us = {1, 3, 5, 7, 9};
unordered_map<string, int> um = {{"a", 1}, {"b", 2}};

// 基本操作与set/map相同
us.insert(11);
um["c"] = 3;

if (us.count(5)) {
    cout << "找到5" << endl;
}
```

### 8.2 何时使用有序/无序容器

| 特性 | set/map | unordered_set/map |
|------|---------|-------------------|
| 实现 | 红黑树 | 哈希表 |
| 有序性 | 有序 | 无序 |
| 查找 | O(log n) | O(1)平均 |
| 迭代器 | 双向 | 前向 |
| 内存 | 较少 | 较多 |

**选择建议：**
- 需要有序：用set/map
- 只需查找：用unordered_set/map
- 需要范围查询：用set/map

---

## 九、课堂练习

### 练习1：去重
使用set对数组去重并排序。

### 练习2：单词频率统计
使用map统计文本中每个单词出现的次数。

### 练习3：第K大元素
使用set维护前K大的元素。

---

## 十、作业

### 基础题
1. 两个数组的交集（LeetCode 349）
2. 有效的字母异位词（LeetCode 242）
3. 两数之和（LeetCode 1）

### 进阶题
1. 前K个高频元素（LeetCode 347）
2. 字母异位词分组（LeetCode 49）
3. 存在重复元素II（LeetCode 219）

### 挑战题
1. LRU缓存（LeetCode 146）
2. 全O(1)的数据结构（LeetCode 432）

---

## 参考资源

1. C++ Reference - set/map
2. LeetCode哈希表标签
3. 《C++ Primer》第11章

---

**下节预告：** 第31课将学习stack、queue与priority_queue。
