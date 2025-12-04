# 第41课：STL综合应用 - 学习笔记

## 核心概念

### 1. STL容器选择策略

选择合适的容器是编写高效代码的关键。不同容器有不同的特点和适用场景：

| 需求 | 推荐容器 | 时间复杂度 | 原因 |
|------|---------|-----------|------|
| 动态数组，随机访问 | vector | 访问O(1)，尾插O(1)均摊 | 连续内存，缓存友好 |
| 去重+有序 | set | 查找/插入O(log n) | 基于红黑树，自动排序去重 |
| 键值映射 | map | 查找/插入O(log n) | 红黑树实现，有序存储 |
| 先进先出 | queue | 入队/出队O(1) | FIFO特性 |
| 后进先出 | stack | 入栈/出栈O(1) | LIFO特性 |
| 优先级调度 | priority_queue | 插入/删除O(log n) | 堆实现，自动排序 |
| 快速查找（无序） | unordered_set/map | 平均O(1) | 哈希表实现 |

### 2. STL容器特性总结

**序列容器：**
- **vector**：动态数组，支持随机访问，尾部插入高效
- **deque**：双端队列，两端插入删除高效
- **list**：双向链表，任意位置插入删除O(1)，但不支持随机访问

**关联容器：**
- **set/map**：基于红黑树，有序存储，查找O(log n)
- **multiset/multimap**：允许重复元素
- **unordered_set/map**：基于哈希表，无序存储，平均O(1)查找

**容器适配器：**
- **stack**：栈，LIFO（后进先出）
- **queue**：队列，FIFO（先进先出）
- **priority_queue**：优先队列，自动维护最大/最小元素

### 3. 容器组合应用

很多复杂问题需要组合使用多个容器：

**map + vector：**统计频率后排序
```cpp
// 统计单词频率，按频率排序
map<string, int> freq;  // 统计频率
vector<pair<string, int>> vec(freq.begin(), freq.end());  // 转为vector
sort(vec.begin(), vec.end(), [](auto& a, auto& b) {
    return a.second > b.second;  // 按频率降序
});
```

**unordered_map + priority_queue：**前K高频问题
```cpp
// 统计频率 + 维护前K大
unordered_map<int, int> count;  // O(1)统计
priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> pq;  // 小根堆
```

**list + unordered_map：**LRU缓存
```cpp
// list保存数据，map快速定位
list<pair<int, int>> cache;
unordered_map<int, list<pair<int, int>>::iterator> map;
```

---

## 关键代码示例

### 示例1：统计单词频率并排序

```cpp
#include <iostream>
#include <sstream>
#include <map>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    string text = "apple banana apple orange banana apple";
    map<string, int> freq;

    // 统计频率
    stringstream ss(text);
    string word;
    while (ss >> word) {
        freq[word]++;
    }

    // 转为vector排序
    vector<pair<string, int>> vec(freq.begin(), freq.end());
    sort(vec.begin(), vec.end(), [](auto& a, auto& b) {
        return a.second > b.second;  // 按频率降序
    });

    // 输出结果
    for (auto& p : vec) {
        cout << p.first << ": " << p.second << endl;
    }

    return 0;
}
```

### 示例2：维护前K大元素

```cpp
#include <iostream>
#include <vector>
#include <queue>
using namespace std;

vector<int> topKElements(vector<int>& nums, int k) {
    // 使用最小堆维护前K大元素
    priority_queue<int, vector<int>, greater<int>> minHeap;

    for (int num : nums) {
        minHeap.push(num);
        if (minHeap.size() > k) {
            minHeap.pop();  // 弹出最小的
        }
    }

    // 提取结果
    vector<int> result;
    while (!minHeap.empty()) {
        result.push_back(minHeap.top());
        minHeap.pop();
    }

    return result;
}

int main() {
    vector<int> nums = {3, 1, 5, 7, 2, 9, 4};
    int k = 3;

    vector<int> result = topKElements(nums, k);

    cout << "前" << k << "大元素：";
    for (int x : result) {
        cout << x << " ";
    }
    cout << endl;

    return 0;
}
```

### 示例3：LRU缓存实现

```cpp
#include <iostream>
#include <list>
#include <unordered_map>
using namespace std;

class LRUCache {
private:
    int capacity;
    list<pair<int, int>> cache;  // {key, value}
    unordered_map<int, list<pair<int, int>>::iterator> map;

public:
    LRUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        if (map.find(key) == map.end()) {
            return -1;
        }

        // 移到最前面（最近使用）
        auto it = map[key];
        cache.splice(cache.begin(), cache, it);

        return it->second;
    }

    void put(int key, int value) {
        if (map.find(key) != map.end()) {
            // 更新已存在的键
            auto it = map[key];
            it->second = value;
            cache.splice(cache.begin(), cache, it);
        } else {
            // 插入新键
            if (cache.size() >= capacity) {
                // 删除最后一个（最久未使用）
                int oldKey = cache.back().first;
                cache.pop_back();
                map.erase(oldKey);
            }

            cache.push_front({key, value});
            map[key] = cache.begin();
        }
    }
};

int main() {
    LRUCache lru(2);  // 容量为2

    lru.put(1, 1);
    lru.put(2, 2);
    cout << lru.get(1) << endl;  // 返回1
    lru.put(3, 3);  // 删除key 2
    cout << lru.get(2) << endl;  // 返回-1
    lru.put(4, 4);  // 删除key 1
    cout << lru.get(1) << endl;  // 返回-1
    cout << lru.get(3) << endl;  // 返回3
    cout << lru.get(4) << endl;  // 返回4

    return 0;
}
```

### 示例4：字母异位词分组

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <algorithm>
using namespace std;

vector<vector<string>> groupAnagrams(vector<string>& strs) {
    unordered_map<string, vector<string>> groups;

    for (const string& s : strs) {
        string key = s;
        sort(key.begin(), key.end());  // 排序后作为key
        groups[key].push_back(s);
    }

    vector<vector<string>> result;
    for (auto& [key, group] : groups) {
        result.push_back(group);
    }

    return result;
}

int main() {
    vector<string> strs = {"eat", "tea", "tan", "ate", "nat", "bat"};

    vector<vector<string>> result = groupAnagrams(strs);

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

### 示例5：前K个高频单词

```cpp
#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <queue>
#include <algorithm>
using namespace std;

vector<string> topKFrequent(vector<string>& words, int k) {
    // 统计频率
    unordered_map<string, int> count;
    for (const string& word : words) {
        count[word]++;
    }

    // 自定义优先队列比较函数
    auto cmp = [](const pair<string, int>& a, const pair<string, int>& b) {
        if (a.second != b.second) {
            return a.second > b.second;  // 频率高的优先级低（小根堆）
        }
        return a.first < b.first;  // 字典序小的优先级低
    };

    priority_queue<pair<string, int>,
                   vector<pair<string, int>>,
                   decltype(cmp)> pq(cmp);

    for (const auto& p : count) {
        pq.push(p);
        if (pq.size() > k) {
            pq.pop();
        }
    }

    vector<string> result;
    while (!pq.empty()) {
        result.push_back(pq.top().first);
        pq.pop();
    }

    reverse(result.begin(), result.end());
    return result;
}

int main() {
    vector<string> words = {"i", "love", "leetcode", "i", "love", "coding"};
    int k = 2;

    vector<string> result = topKFrequent(words, k);

    cout << "前" << k << "个高频单词：";
    for (const string& word : result) {
        cout << word << " ";
    }
    cout << endl;

    return 0;
}
```

---

## 性能优化技巧

### 1. 预分配空间

```cpp
// 避免频繁扩容
vector<int> vec;
vec.reserve(1000);  // 预分配1000个元素的空间

for (int i = 0; i < 1000; i++) {
    vec.push_back(i);  // 不会触发扩容
}
```

### 2. 使用引用避免复制

```cpp
// 错误：每次迭代都会复制item
for (auto item : container) {
    cout << item << endl;
}

// 正确：使用const引用，避免复制
for (const auto& item : container) {
    cout << item << endl;
}

// 需要修改时使用非const引用
for (auto& item : container) {
    item *= 2;
}
```

### 3. emplace减少拷贝

```cpp
vector<pair<int, int>> vec;

// push_back：先构造临时对象，再拷贝
vec.push_back({1, 2});

// emplace_back：直接在容器中构造对象
vec.emplace_back(1, 2);

// 对于复杂对象，性能提升更明显
map<int, string> m;
m.emplace(1, "hello");  // 直接构造
m.insert({2, "world"}); // 先构造pair再插入
```

---

## 常见错误

### 错误1：迭代器失效

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// 错误：erase后迭代器失效
for (auto it = vec.begin(); it != vec.end(); it++) {
    if (*it % 2 == 0) {
        vec.erase(it);  // 迭代器失效！
    }
}

// 正确：使用erase的返回值
for (auto it = vec.begin(); it != vec.end(); ) {
    if (*it % 2 == 0) {
        it = vec.erase(it);  // erase返回下一个有效迭代器
    } else {
        it++;
    }
}
```

**原因：**erase操作会使被删除元素及其后面的迭代器失效。

### 错误2：map的[]操作陷阱

```cpp
map<int, int> m;

// 错误：会创建不存在的键
if (m[10] == 0) {  // 此时m[10]被创建并初始化为0
    cout << "不存在" << endl;
}
cout << m.size() << endl;  // 输出1，键10被创建了！

// 正确：使用count或find检查
if (m.count(10) == 0) {
    cout << "不存在" << endl;
}

// 或使用find
if (m.find(10) == m.end()) {
    cout << "不存在" << endl;
}
```

**原因：**map的[]操作符会在键不存在时自动创建键值对。

### 错误3：引用失效

```cpp
vector<int> vec = {1, 2, 3};
int& ref = vec[0];

vec.push_back(4);  // 可能触发扩容
// ref可能已失效！

// 正确：重新获取引用
ref = vec[0];
```

**原因：**vector扩容时会重新分配内存，原有的引用和指针都会失效。

---

## 调试技巧

### 1. 打印容器内容

```cpp
// 打印vector
template<typename T>
void print(const vector<T>& vec) {
    for (const auto& x : vec) {
        cout << x << " ";
    }
    cout << endl;
}

// 打印map
template<typename K, typename V>
void print(const map<K, V>& m) {
    for (const auto& [k, v] : m) {
        cout << k << ": " << v << endl;
    }
}
```

### 2. 边界检查

```cpp
vector<int> vec = {1, 2, 3, 4, 5};

// at()会检查边界
try {
    cout << vec.at(100) << endl;
} catch (const out_of_range& e) {
    cout << "越界错误: " << e.what() << endl;
}

// map的at()也会检查键是否存在
map<int, int> m = {{1, 10}, {2, 20}};
try {
    cout << m.at(3) << endl;
} catch (const out_of_range& e) {
    cout << "键不存在: " << e.what() << endl;
}
```

---

## 课后作业

### 必做题

1. **两数之和（LeetCode 1）**
   - 题目链接：https://leetcode.cn/problems/two-sum/
   - 难度：简单
   - 知识点：哈希表、unordered_map

2. **两个数组的交集（LeetCode 349）**
   - 题目链接：https://leetcode.cn/problems/intersection-of-two-arrays/
   - 难度：简单
   - 知识点：set去重

3. **有效的字母异位词（LeetCode 242）**
   - 题目链接：https://leetcode.cn/problems/valid-anagram/
   - 难度：简单
   - 知识点：map统计频率

### 进阶题

1. **前K个高频元素（LeetCode 347）**
   - 题目链接：https://leetcode.cn/problems/top-k-frequent-elements/
   - 难度：中等
   - 知识点：map + priority_queue

2. **字母异位词分组（LeetCode 49）**
   - 题目链接：https://leetcode.cn/problems/group-anagrams/
   - 难度：中等
   - 知识点：map分组

3. **前K个高频单词（LeetCode 692）**
   - 题目链接：https://leetcode.cn/problems/top-k-frequent-words/
   - 难度：中等
   - 知识点：自定义优先队列比较函数

### 挑战题

1. **LRU缓存（LeetCode 146）**
   - 题目链接：https://leetcode.cn/problems/lru-cache/
   - 难度：中等
   - 知识点：list + unordered_map

2. **设计推特（LeetCode 355）**
   - 题目链接：https://leetcode.cn/problems/design-twitter/
   - 难度：中等
   - 知识点：综合运用多种容器

3. **全O(1)的数据结构（LeetCode 432）**
   - 题目链接：https://leetcode.cn/problems/all-oone-data-structure/
   - 难度：困难
   - 知识点：设计支持O(1)增删改查的数据结构

---

## 重点记忆

### STL容器时间复杂度对照表

| 容器 | 访问 | 插入 | 删除 | 查找 |
|------|------|------|------|------|
| vector | O(1) | 尾部O(1)均摊 | 尾部O(1) | O(n) |
| deque | O(1) | 两端O(1) | 两端O(1) | O(n) |
| list | O(n) | O(1) | O(1) | O(n) |
| set/map | - | O(log n) | O(log n) | O(log n) |
| unordered_set/map | - | O(1)平均 | O(1)平均 | O(1)平均 |
| stack | 栈顶O(1) | 栈顶O(1) | 栈顶O(1) | - |
| queue | 队首O(1) | 队尾O(1) | 队首O(1) | - |
| priority_queue | 堆顶O(1) | O(log n) | 堆顶O(log n) | - |

### 容器选择原则

1. **需要随机访问**：使用vector或deque
2. **需要快速查找**：使用set/map或unordered_set/map
3. **需要排序**：使用set/map或priority_queue
4. **需要频繁插入删除**：使用list
5. **需要栈/队列**：使用stack/queue

### 性能优化要点

1. **预分配空间**：reserve()减少扩容
2. **使用引用**：const auto& 避免复制
3. **直接构造**：emplace()减少拷贝
4. **选择合适容器**：根据操作特点选择
5. **避免不必要操作**：如频繁的clear和resize

### 常见陷阱总结

1. **迭代器失效**：erase、insert、resize后要注意
2. **map的[]**：会创建不存在的键
3. **引用失效**：vector扩容后引用失效
4. **优先队列不能遍历**：只能访问堆顶
5. **unordered容器的hash冲突**：最坏情况O(n)

---

## 学习建议

1. **多练习LeetCode题目**：熟悉STL的各种用法
2. **阅读cppreference文档**：了解容器的详细特性
3. **注意时间复杂度**：选择合适的容器和操作
4. **编写模板函数**：提高代码复用性
5. **学会调试**：使用打印、断点等方法定位问题

---

**下节预告：**第42课将进行阶段测试与总结，检验第二阶段学习成果。
