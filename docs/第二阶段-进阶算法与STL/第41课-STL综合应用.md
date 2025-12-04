# 第40课：STL综合应用

## 课程信息
- 课时：2课时
- 难度：中等
- 类型：综合练习
- 目标：灵活运用STL解决实际问题

## 教学目标
1. 掌握容器选择策略
2. 综合运用多种STL容器
3. 提高代码实现能力
4. 掌握STL性能优化
5. 培养算法思维

## 知识点回顾
- vector、set、map
- stack、queue、priority_queue
- 常用算法函数
- string操作
- pair与tuple

---

## 一、容器选择策略

### 1.1 场景对比

| 需求 | 推荐容器 | 原因 |
|------|---------|------|
| 动态数组 | vector | 随机访问O(1) |
| 去重+有序 | set | 自动去重排序 |
| 键值映射 | map | 查找O(log n) |
| 先进先出 | queue | FIFO |
| 后进先出 | stack | LIFO |
| 优先级 | priority_queue | 自动排序 |
| 快速查找 | unordered_set/map | O(1)查找 |

### 1.2 综合选择示例

```cpp
// 场景1：统计单词频率，按频率排序
string text = "apple banana apple orange banana apple";
map<string, int> freq;

stringstream ss(text);
string word;
while (ss >> word) {
    freq[word]++;
}

// 转为vector排序
vector<pair<string, int>> vec(freq.begin(), freq.end());
sort(vec.begin(), vec.end(), [](auto& a, auto& b) {
    return a.second > b.second;
});

// 场景2：维护前K大元素
priority_queue<int, vector<int>, greater<int>> minHeap;
for (int num : nums) {
    minHeap.push(num);
    if (minHeap.size() > k) {
        minHeap.pop();
    }
}
```

---

## 二、综合案例

### 2.1 例题：LRU缓存

```cpp
// LeetCode 146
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

        // 移到最前面
        auto it = map[key];
        cache.splice(cache.begin(), cache, it);

        return it->second;
    }

    void put(int key, int value) {
        if (map.find(key) != map.end()) {
            // 更新
            auto it = map[key];
            it->second = value;
            cache.splice(cache.begin(), cache, it);
        } else {
            // 插入
            if (cache.size() >= capacity) {
                // 删除最后一个
                int oldKey = cache.back().first;
                cache.pop_back();
                map.erase(oldKey);
            }

            cache.push_front({key, value});
            map[key] = cache.begin();
        }
    }
};
```

### 2.2 例题：前K个高频单词

```cpp
// LeetCode 692
vector<string> topKFrequent(vector<string>& words, int k) {
    // 统计频率
    unordered_map<string, int> count;
    for (const string& word : words) {
        count[word]++;
    }

    // 自定义优先队列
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
```

### 2.3 例题：字母异位词分组

```cpp
// LeetCode 49
vector<vector<string>> groupAnagrams(vector<string>& strs) {
    unordered_map<string, vector<string>> groups;

    for (const string& s : strs) {
        string key = s;
        sort(key.begin(), key.end());
        groups[key].push_back(s);
    }

    vector<vector<string>> result;
    for (auto& [key, group] : groups) {
        result.push_back(group);
    }

    return result;
}
```

---

## 三、性能优化

### 3.1 预分配空间

```cpp
// 避免频繁扩容
vector<int> vec;
vec.reserve(1000);  // 预分配

// map提前插入
map<int, vector<int>> m;
for (int i = 0; i < n; i++) {
    m[key].push_back(value);  // 自动创建vector
}
```

### 3.2 引用避免复制

```cpp
// 错误：复制
for (auto item : container) {
    // ...
}

// 正确：引用
for (const auto& item : container) {
    // ...
}
```

### 3.3 emplace减少拷贝

```cpp
vector<pair<int, int>> vec;

// push_back：先构造临时对象，再拷贝
vec.push_back({1, 2});

// emplace_back：直接在容器中构造
vec.emplace_back(1, 2);
```

---

## 四、调试技巧

### 4.1 打印容器

```cpp
template<typename T>
void print(const vector<T>& vec) {
    for (const auto& x : vec) {
        cout << x << " ";
    }
    cout << endl;
}

template<typename K, typename V>
void print(const map<K, V>& m) {
    for (const auto& [k, v] : m) {
        cout << k << ": " << v << endl;
    }
}
```

### 4.2 检查边界

```cpp
// at()会检查边界
try {
    cout << vec.at(100) << endl;
} catch (const out_of_range& e) {
    cout << "越界: " << e.what() << endl;
}
```

---

## 五、STL常见陷阱

### 5.1 迭代器失效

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
        it = vec.erase(it);
    } else {
        it++;
    }
}
```

### 5.2 map的[]陷阱

```cpp
map<int, int> m;

// 会创建不存在的键
if (m[10] == 0) {  // 创建了m[10] = 0
    // ...
}

// 正确：使用count或find
if (m.count(10) && m[10] == 0) {
    // ...
}
```

---

## 六、实战练习

### 练习1：设计推特

```cpp
// LeetCode 355 - 综合运用多种STL
class Twitter {
private:
    int timestamp;
    unordered_map<int, set<int>> followers;
    unordered_map<int, vector<pair<int, int>>> tweets;  // {time, tweetId}

public:
    Twitter() : timestamp(0) {}

    void postTweet(int userId, int tweetId) {
        tweets[userId].push_back({timestamp++, tweetId});
    }

    vector<int> getNewsFeed(int userId) {
        priority_queue<pair<int, int>> pq;

        // 用户自己的推文
        for (const auto& tweet : tweets[userId]) {
            pq.push(tweet);
        }

        // 关注者的推文
        for (int followeeId : followers[userId]) {
            for (const auto& tweet : tweets[followeeId]) {
                pq.push(tweet);
            }
        }

        vector<int> result;
        for (int i = 0; i < 10 && !pq.empty(); i++) {
            result.push_back(pq.top().second);
            pq.pop();
        }

        return result;
    }

    void follow(int followerId, int followeeId) {
        if (followerId != followeeId) {
            followers[followerId].insert(followeeId);
        }
    }

    void unfollow(int followerId, int followeeId) {
        followers[followerId].erase(followeeId);
    }
};
```

---

## 七、课堂练习

### 练习1：时间复杂度分析
分析不同STL操作的时间复杂度。

### 练习2：容器选择
针对不同场景选择合适的容器。

### 练习3：综合应用
实现一个简单的数据结构。

---

## 八、作业

### 基础题
1. 两数之和（LeetCode 1）
2. 两个数组的交集（LeetCode 349）
3. 有效的字母异位词（LeetCode 242）

### 进阶题
1. 前K个高频元素（LeetCode 347）
2. 字母异位词分组（LeetCode 49）
3. 前K个高频单词（LeetCode 692）

### 挑战题
1. LRU缓存（LeetCode 146）
2. 设计推特（LeetCode 355）
3. 全O(1)的数据结构（LeetCode 432）

---

## 九、学习总结

### STL容器速查表

```
序列容器：
- vector: 动态数组，随机访问O(1)
- deque: 双端队列，两端操作O(1)
- list: 双向链表，插入删除O(1)

关联容器：
- set/map: 有序，查找O(log n)
- multiset/multimap: 允许重复
- unordered_set/map: 无序，查找O(1)

容器适配器：
- stack: 栈，LIFO
- queue: 队列，FIFO
- priority_queue: 优先队列
```

---

**下节预告：** 第36课将进行阶段测试与总结，检验学习成果。
