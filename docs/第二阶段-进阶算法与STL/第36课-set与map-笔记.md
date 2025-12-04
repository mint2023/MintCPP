# 第36课：set与map - 学习笔记

## 核心概念

### 1. set基础

**set是有序集合**，具有以下特点：
- 元素唯一，自动去重
- 元素自动排序（默认升序）
- 基于红黑树实现
- 查找、插入、删除效率O(log n)

**set的应用场景：**
- 需要去重的数据
- 需要维护有序集合
- 快速查找元素是否存在
- 求交集、并集、差集

### 2. map基础

**map是键值对容器**，具有以下特点：
- 键（key）唯一
- 按键自动排序
- 基于红黑树实现
- 查找、插入、删除效率O(log n)

**map的应用场景：**
- 统计频率（字符、单词、数字等）
- 建立映射关系
- 快速查找对应值
- 字典、计数器

### 3. 红黑树 vs 哈希表

| 特性 | set/map（红黑树） | unordered_set/map（哈希表） |
|------|------------------|---------------------------|
| 有序性 | 有序 | 无序 |
| 查找时间 | O(log n) | O(1) 平均 |
| 插入时间 | O(log n) | O(1) 平均 |
| 删除时间 | O(log n) | O(1) 平均 |
| 内存占用 | 较少 | 较多 |
| 支持操作 | lower_bound, upper_bound | 不支持 |

## 关键代码示例

### 1. set基本操作

```cpp
#include <set>
using namespace std;

// 声明和初始化
set<int> s1;                           // 空set
set<int> s2 = {3, 1, 4, 1, 5, 9};     // {1, 3, 4, 5, 9}
set<int, greater<int>> s3 = {1, 3, 5}; // {5, 3, 1} 降序

// 插入
s1.insert(10);
s1.insert(20);
s1.insert(10);  // 重复元素不会插入

// 删除
s1.erase(10);   // 删除值为10的元素
s1.clear();     // 清空

// 查找
if (s1.find(20) != s1.end()) {
    cout << "找到20" << endl;
}

// count（只能是0或1）
if (s1.count(20)) {
    cout << "20存在" << endl;
}

// 大小和判空
cout << s1.size() << endl;
cout << s1.empty() << endl;
```

### 2. set遍历

```cpp
set<int> s = {1, 3, 5, 7, 9};

// 正向遍历
for (auto it = s.begin(); it != s.end(); it++) {
    cout << *it << " ";
}

// 范围for（推荐）
for (int x : s) {
    cout << x << " ";
}

// 反向遍历
for (auto it = s.rbegin(); it != s.rend(); it++) {
    cout << *it << " ";
}
```

### 3. lower_bound和upper_bound

```cpp
set<int> s = {1, 3, 5, 7, 9};

// lower_bound：第一个 >= x 的元素
auto it1 = s.lower_bound(5);  // 指向5
auto it2 = s.lower_bound(6);  // 指向7

// upper_bound：第一个 > x 的元素
auto it3 = s.upper_bound(5);  // 指向7
auto it4 = s.upper_bound(6);  // 指向7

// 查找区间 [3, 7]
auto left = s.lower_bound(3);
auto right = s.upper_bound(7);
for (auto it = left; it != right; it++) {
    cout << *it << " ";  // 输出：3 5 7
}
```

### 4. multiset

```cpp
#include <set>

multiset<int> ms = {1, 2, 2, 3, 3, 3};

// 插入重复元素
ms.insert(2);

// count统计个数
cout << ms.count(2) << endl;  // 3

// erase删除所有相同元素
ms.erase(2);  // 删除所有2

// 只删除一个元素
auto it = ms.find(3);
if (it != ms.end()) {
    ms.erase(it);  // 只删除一个3
}

// 获取最小值和最大值
cout << *ms.begin() << endl;   // 最小值
cout << *ms.rbegin() << endl;  // 最大值
```

### 5. map基本操作

```cpp
#include <map>
using namespace std;

// 声明和初始化
map<string, int> m1;
map<string, int> m2 = {
    {"apple", 3},
    {"banana", 2},
    {"orange", 5}
};

// 插入
m1["apple"] = 3;
m1.insert({"banana", 2});
m1.insert(make_pair("orange", 5));

// 访问和修改
cout << m1["apple"] << endl;  // 3
m1["apple"] = 10;

// 查找
if (m1.find("apple") != m1.end()) {
    cout << "找到apple" << endl;
}

// count
if (m1.count("apple")) {
    cout << "apple存在" << endl;
}

// 删除
m1.erase("apple");

// 大小和清空
cout << m1.size() << endl;
m1.clear();
```

### 6. map遍历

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

// 范围for
for (auto& pair : m) {
    cout << pair.first << ": " << pair.second << endl;
}

// 结构化绑定（C++17）
for (auto& [key, value] : m) {
    cout << key << ": " << value << endl;
}
```

### 7. map统计应用

```cpp
// 字符频率统计
string s = "hello world";
map<char, int> cnt;

for (char c : s) {
    cnt[c]++;
}

for (auto& [ch, count] : cnt) {
    cout << ch << ": " << count << endl;
}

// 单词频率统计
string text = "apple banana apple orange banana apple";
map<string, int> wordCount;

// 简化示例（实际需要按空格分割）
wordCount["apple"] = 3;
wordCount["banana"] = 2;
wordCount["orange"] = 1;
```

### 8. multimap

```cpp
#include <map>

multimap<string, int> mm;

// 插入（键可以重复）
mm.insert({"apple", 3});
mm.insert({"apple", 5});
mm.insert({"banana", 2});

// count统计某个键的个数
cout << mm.count("apple") << endl;  // 2

// equal_range获取某个键的所有元素
auto range = mm.equal_range("apple");
for (auto it = range.first; it != range.second; it++) {
    cout << it->second << " ";  // 3 5
}

// 注意：multimap不能使用[]运算符
```

### 9. unordered_set和unordered_map

```cpp
#include <unordered_set>
#include <unordered_map>

// 无序集合
unordered_set<int> us = {1, 3, 5, 7, 9};
us.insert(11);

if (us.count(5)) {
    cout << "找到5" << endl;
}

// 无序映射
unordered_map<string, int> um = {{"a", 1}, {"b", 2}};
um["c"] = 3;

// 基本操作与set/map相同，但查找更快O(1)
```

## 常见错误

### 1. map的[]运算符陷阱

```cpp
map<string, int> m;

// 错误：[]会自动创建不存在的键
cout << m["apple"] << endl;  // 输出0，并创建了键"apple"
cout << m.size() << endl;     // 1

// 安全的查找方式
if (m.count("banana")) {
    cout << m["banana"] << endl;
} else {
    cout << "banana不存在" << endl;
}

// 或使用find
auto it = m.find("banana");
if (it != m.end()) {
    cout << it->second << endl;
}
```

### 2. set/map元素不可修改

```cpp
set<int> s = {1, 2, 3, 4, 5};

// 错误：不能通过迭代器修改set元素（会破坏有序性）
// for (auto it = s.begin(); it != s.end(); it++) {
//     *it = *it * 2;  // 编译错误
// }

// 正确做法：删除旧元素，插入新元素
set<int> newSet;
for (int x : s) {
    newSet.insert(x * 2);
}
s = newSet;
```

### 3. 迭代器失效

```cpp
set<int> s = {1, 2, 3, 4, 5};

// 错误：删除元素后迭代器失效
for (auto it = s.begin(); it != s.end(); it++) {
    if (*it % 2 == 0) {
        s.erase(it);  // 错误：it失效
    }
}

// 正确写法
for (auto it = s.begin(); it != s.end(); ) {
    if (*it % 2 == 0) {
        it = s.erase(it);  // erase返回下一个有效迭代器
    } else {
        it++;
    }
}
```

### 4. 自定义类型作为键

```cpp
struct Point {
    int x, y;

    // 必须定义比较函数
    bool operator<(const Point& other) const {
        if (x != other.x) return x < other.x;
        return y < other.y;
    }
};

set<Point> points;
points.insert({1, 2});
points.insert({3, 4});

map<Point, string> pointMap;
pointMap[{1, 2}] = "A";
```

## 示例程序

### 示例1：两个数组的交集

```cpp
#include <iostream>
#include <vector>
#include <set>
using namespace std;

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

int main() {
    vector<int> nums1 = {1, 2, 2, 1};
    vector<int> nums2 = {2, 2};

    vector<int> result = intersection(nums1, nums2);

    cout << "交集: ";
    for (int num : result) {
        cout << num << " ";
    }
    cout << endl;

    return 0;
}
```

### 示例2：有效的字母异位词

```cpp
#include <iostream>
#include <string>
#include <map>
using namespace std;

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

int main() {
    string s = "anagram";
    string t = "nagaram";

    if (isAnagram(s, t)) {
        cout << "是字母异位词" << endl;
    } else {
        cout << "不是字母异位词" << endl;
    }

    return 0;
}
```

### 示例3：两数之和

```cpp
#include <iostream>
#include <vector>
#include <map>
using namespace std;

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

int main() {
    vector<int> nums = {2, 7, 11, 15};
    int target = 9;

    vector<int> result = twoSum(nums, target);

    cout << "索引: " << result[0] << ", " << result[1] << endl;

    return 0;
}
```

### 示例4：前K个高频元素

```cpp
#include <iostream>
#include <vector>
#include <unordered_map>
#include <queue>
using namespace std;

vector<int> topKFrequent(vector<int>& nums, int k) {
    unordered_map<int, int> count;
    for (int num : nums) {
        count[num]++;
    }

    auto cmp = [](pair<int,int> a, pair<int,int> b) {
        return a.second > b.second;
    };

    priority_queue<pair<int,int>, vector<pair<int,int>>, decltype(cmp)> pq(cmp);

    for (auto& p : count) {
        pq.push(p);
        if (pq.size() > k) {
            pq.pop();
        }
    }

    vector<int> result;
    while (!pq.empty()) {
        result.push_back(pq.top().first);
        pq.pop();
    }

    return result;
}

int main() {
    vector<int> nums = {1, 1, 1, 2, 2, 3};
    int k = 2;

    vector<int> result = topKFrequent(nums, k);

    cout << "前" << k << "个高频元素: ";
    for (int num : result) {
        cout << num << " ";
    }
    cout << endl;

    return 0;
}
```

### 示例5：字母异位词分组

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
using namespace std;

vector<vector<string>> groupAnagrams(vector<string>& strs) {
    map<string, vector<string>> m;

    for (string& str : strs) {
        string key = str;
        sort(key.begin(), key.end());
        m[key].push_back(str);
    }

    vector<vector<string>> result;
    for (auto& [key, group] : m) {
        result.push_back(group);
    }

    return result;
}

int main() {
    vector<string> strs = {"eat", "tea", "tan", "ate", "nat", "bat"};

    vector<vector<string>> result = groupAnagrams(strs);

    cout << "分组结果:" << endl;
    for (auto& group : result) {
        cout << "[";
        for (int i = 0; i < group.size(); i++) {
            cout << group[i];
            if (i < group.size() - 1) cout << ", ";
        }
        cout << "]" << endl;
    }

    return 0;
}
```

## 课后作业

### 必做题

1. **两个数组的交集（LeetCode 349）**
   - 题目链接：https://leetcode.cn/problems/intersection-of-two-arrays/
   - 难度：简单
   - 知识点：set、去重

2. **有效的字母异位词（LeetCode 242）**
   - 题目链接：https://leetcode.cn/problems/valid-anagram/
   - 难度：简单
   - 知识点：map、字符统计

3. **两数之和（LeetCode 1）**
   - 题目链接：https://leetcode.cn/problems/two-sum/
   - 难度：简单
   - 知识点：map、哈希表

### 选做题

1. **前K个高频元素（LeetCode 347）**
   - 题目链接：https://leetcode.cn/problems/top-k-frequent-elements/
   - 难度：中等
   - 知识点：map统计、优先队列

2. **字母异位词分组（LeetCode 49）**
   - 题目链接：https://leetcode.cn/problems/group-anagrams/
   - 难度：中等
   - 知识点：map、排序

3. **存在重复元素II（LeetCode 219）**
   - 题目链接：https://leetcode.cn/problems/contains-duplicate-ii/
   - 难度：简单
   - 知识点：map、滑动窗口

### 挑战题

1. **LRU缓存（LeetCode 146）**
   - 题目链接：https://leetcode.cn/problems/lru-cache/
   - 难度：中等
   - 知识点：map、双向链表

2. **全O(1)的数据结构（LeetCode 432）**
   - 题目链接：https://leetcode.cn/problems/all-oone-data-structure/
   - 难度：困难
   - 知识点：map、双向链表、设计

## 重点记忆

### set/map操作时间复杂度

| 操作 | set/map | unordered_set/map |
|------|---------|-------------------|
| 插入 | O(log n) | O(1) 平均 |
| 删除 | O(log n) | O(1) 平均 |
| 查找 | O(log n) | O(1) 平均 |
| 遍历 | O(n) | O(n) |

### 容器选择指南

| 需求 | 推荐容器 |
|------|---------|
| 去重 | set / unordered_set |
| 有序 | set / map |
| 快速查找 | unordered_set / unordered_map |
| 范围查询 | set / map（支持lower_bound） |
| 统计频率 | map / unordered_map |
| 允许重复 | multiset / multimap |

### 常用成员函数总结

```cpp
// set/map通用操作
insert(x)           // 插入
erase(x)            // 删除
find(x)             // 查找，返回迭代器
count(x)            // 统计个数（0或1）
size()              // 元素个数
empty()             // 是否为空
clear()             // 清空

// set/map特有操作
lower_bound(x)      // 第一个 >= x 的元素
upper_bound(x)      // 第一个 > x 的元素

// map特有操作
m[key]              // 访问或插入
m.at(key)           // 访问（不存在会抛异常）

// multiset/multimap特有
equal_range(x)      // 返回所有等于x的元素范围
```

### 使用建议

1. **需要有序时用set/map**
2. **只需查找时用unordered_set/map**
3. **需要范围查询时用set/map**
4. **map[]会创建键，find不会**
5. **自定义类型需要定义比较函数**

---

**下节预告：** 第37课将学习stack、queue与priority_queue，掌握容器适配器的使用。
