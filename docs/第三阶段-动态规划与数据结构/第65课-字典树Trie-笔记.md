# 第65课：字典树Trie - 学习笔记

## 核心概念

### 1. 字典树定义

**字典树（Trie/前缀树）**：一种树形数据结构，用于高效存储和检索字符串集合。

**核心特点：**
- 利用字符串的**公共前缀**减少查询时间
- 每个节点代表一个字符
- 从根到某节点的路径构成一个前缀
- 空间换时间的典型应用

### 2. 字典树的优缺点

| 特性 | 说明 |
|------|------|
| 查找效率 | O(m)，m为字符串长度 |
| 哈希冲突 | 无需哈希函数，没有冲突 |
| 前缀匹配 | 天然支持，适合自动补全 |
| 空间消耗 | 较大，需要优化 |
| 单次查找 | 不如哈希表快 |

### 3. 应用场景

1. **搜索引擎**：关键词提示
2. **输入法**：词汇联想
3. **网络路由**：IP最长前缀匹配
4. **拼写检查**：单词验证
5. **字符串统计**：前缀计数

---

## 关键代码实现

### 1. 基本节点结构

#### 数组实现（适合小字符集）

```cpp
struct TrieNode {
    TrieNode* children[26];  // 26个小写字母
    bool isEnd;              // 是否为单词结尾
    int count;               // 单词出现次数

    TrieNode() {
        for (int i = 0; i < 26; i++) {
            children[i] = nullptr;
        }
        isEnd = false;
        count = 0;
    }
};
```

**优点：** 访问速度快 O(1)
**缺点：** 空间浪费大

#### 哈希表实现（适合大字符集）

```cpp
struct TrieNode {
    unordered_map<char, TrieNode*> children;
    bool isEnd;

    TrieNode() {
        isEnd = false;
    }
};
```

**优点：** 节省空间
**缺点：** 访问速度略慢

### 2. 基本操作

#### 插入操作

```cpp
class Trie {
private:
    TrieNode* root;

public:
    Trie() {
        root = new TrieNode();
    }

    void insert(string word) {
        TrieNode* node = root;

        for (char c : word) {
            int idx = c - 'a';

            if (node->children[idx] == nullptr) {
                node->children[idx] = new TrieNode();
            }

            node = node->children[idx];
        }

        node->isEnd = true;
        node->count++;
    }
};
```

**时间复杂度：** O(m)
**空间复杂度：** O(m)，最坏情况

#### 精确查找

```cpp
bool search(string word) {
    TrieNode* node = root;

    for (char c : word) {
        int idx = c - 'a';

        if (node->children[idx] == nullptr) {
            return false;
        }

        node = node->children[idx];
    }

    return node->isEnd;
}
```

**关键点：** 必须检查 `isEnd` 标记

#### 前缀查找

```cpp
bool startsWith(string prefix) {
    TrieNode* node = root;

    for (char c : prefix) {
        int idx = c - 'a';

        if (node->children[idx] == nullptr) {
            return false;
        }

        node = node->children[idx];
    }

    return true;  // 只要路径存在即可
}
```

**与精确查找的区别：** 不需要检查 `isEnd`

#### 删除操作

```cpp
bool remove(TrieNode* node, string word, int depth) {
    if (node == nullptr) {
        return false;
    }

    // 到达单词末尾
    if (depth == word.size()) {
        if (!node->isEnd) {
            return false;  // 单词不存在
        }

        node->isEnd = false;
        node->count = 0;

        // 如果没有子节点，可以删除
        for (int i = 0; i < 26; i++) {
            if (node->children[i] != nullptr) {
                return false;
            }
        }
        return true;
    }

    // 递归删除
    int idx = word[depth] - 'a';
    if (remove(node->children[idx], word, depth + 1)) {
        delete node->children[idx];
        node->children[idx] = nullptr;

        // 检查当前节点是否可以删除
        if (!node->isEnd) {
            for (int i = 0; i < 26; i++) {
                if (node->children[i] != nullptr) {
                    return false;
                }
            }
            return true;
        }
    }

    return false;
}
```

---

## 常见应用示例

### 1. 通配符搜索（LeetCode 211）

```cpp
class WordDictionary {
private:
    struct TrieNode {
        TrieNode* children[26];
        bool isEnd;

        TrieNode() {
            for (int i = 0; i < 26; i++) {
                children[i] = nullptr;
            }
            isEnd = false;
        }
    };

    TrieNode* root;

    bool searchHelper(string& word, int index, TrieNode* node) {
        if (index == word.size()) {
            return node->isEnd;
        }

        char c = word[index];

        if (c == '.') {
            // 尝试所有可能的字符
            for (int i = 0; i < 26; i++) {
                if (node->children[i] != nullptr) {
                    if (searchHelper(word, index + 1, node->children[i])) {
                        return true;
                    }
                }
            }
            return false;
        } else {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                return false;
            }
            return searchHelper(word, index + 1, node->children[idx]);
        }
    }

public:
    WordDictionary() {
        root = new TrieNode();
    }

    void addWord(string word) {
        TrieNode* node = root;
        for (char c : word) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                node->children[idx] = new TrieNode();
            }
            node = node->children[idx];
        }
        node->isEnd = true;
    }

    bool search(string word) {
        return searchHelper(word, 0, root);
    }
};
```

### 2. 自动补全

```cpp
class AutoComplete {
private:
    struct TrieNode {
        TrieNode* children[26];
        bool isEnd;
        string word;

        TrieNode() {
            for (int i = 0; i < 26; i++) {
                children[i] = nullptr;
            }
            isEnd = false;
        }
    };

    TrieNode* root;

    void collectWords(TrieNode* node, vector<string>& result) {
        if (node == nullptr) return;

        if (node->isEnd) {
            result.push_back(node->word);
        }

        for (int i = 0; i < 26; i++) {
            if (node->children[i] != nullptr) {
                collectWords(node->children[i], result);
            }
        }
    }

public:
    AutoComplete() {
        root = new TrieNode();
    }

    void insert(string word) {
        TrieNode* node = root;
        for (char c : word) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                node->children[idx] = new TrieNode();
            }
            node = node->children[idx];
        }
        node->isEnd = true;
        node->word = word;
    }

    vector<string> getWordsWithPrefix(string prefix) {
        vector<string> result;
        TrieNode* node = root;

        // 找到前缀对应的节点
        for (char c : prefix) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                return result;
            }
            node = node->children[idx];
        }

        // 收集所有以该前缀开始的单词
        collectWords(node, result);
        return result;
    }
};
```

### 3. 单词计数

```cpp
class WordCounter {
private:
    struct TrieNode {
        TrieNode* children[26];
        int prefixCount;  // 经过该节点的单词数量
        int wordCount;    // 以该节点结尾的单词数量

        TrieNode() {
            for (int i = 0; i < 26; i++) {
                children[i] = nullptr;
            }
            prefixCount = 0;
            wordCount = 0;
        }
    };

    TrieNode* root;

public:
    WordCounter() {
        root = new TrieNode();
    }

    void insert(string word) {
        TrieNode* node = root;
        for (char c : word) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                node->children[idx] = new TrieNode();
            }
            node = node->children[idx];
            node->prefixCount++;
        }
        node->wordCount++;
    }

    int countWordsEqualTo(string word) {
        TrieNode* node = root;
        for (char c : word) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                return 0;
            }
            node = node->children[idx];
        }
        return node->wordCount;
    }

    int countWordsStartingWith(string prefix) {
        TrieNode* node = root;
        for (char c : prefix) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                return 0;
            }
            node = node->children[idx];
        }
        return node->prefixCount;
    }
};
```

---

## 01字典树（异或问题）

### 1. 基本原理

**应用场景：**
- 求数组中两个数的最大异或值
- 异或最小值
- 异或和相关问题

**核心思想：**
- 将数字的二进制表示插入字典树
- 每个节点只有0和1两个子节点
- 贪心策略：尽量选择相反的位

### 2. 节点结构

```cpp
struct TrieNode {
    TrieNode* children[2];  // 只有0和1两个子节点

    TrieNode() {
        children[0] = nullptr;
        children[1] = nullptr;
    }
};
```

### 3. 最大异或值问题

```cpp
class Solution {
private:
    struct TrieNode {
        TrieNode* children[2];
        TrieNode() {
            children[0] = nullptr;
            children[1] = nullptr;
        }
    };

    TrieNode* root;

    void insert(int num) {
        TrieNode* node = root;

        // 从最高位开始插入（假设31位整数）
        for (int i = 30; i >= 0; i--) {
            int bit = (num >> i) & 1;

            if (node->children[bit] == nullptr) {
                node->children[bit] = new TrieNode();
            }

            node = node->children[bit];
        }
    }

    int findMaxXor(int num) {
        TrieNode* node = root;
        int maxXor = 0;

        for (int i = 30; i >= 0; i--) {
            int bit = (num >> i) & 1;
            int oppositeBit = 1 - bit;

            // 贪心：尽量选择相反的位
            if (node->children[oppositeBit] != nullptr) {
                maxXor |= (1 << i);
                node = node->children[oppositeBit];
            } else {
                node = node->children[bit];
            }
        }

        return maxXor;
    }

public:
    int findMaximumXOR(vector<int>& nums) {
        root = new TrieNode();

        // 构建01字典树
        for (int num : nums) {
            insert(num);
        }

        // 对每个数查找最大异或值
        int result = 0;
        for (int num : nums) {
            result = max(result, findMaxXor(num));
        }

        return result;
    }
};
```

**时间复杂度：** O(n × 31) = O(n)
**空间复杂度：** O(n × 31) = O(n)

---

## 常见错误

### 1. 忘记检查isEnd标记

```cpp
// ❌ 错误：精确查找时忘记检查isEnd
bool search(string word) {
    TrieNode* node = root;
    for (char c : word) {
        int idx = c - 'a';
        if (node->children[idx] == nullptr) return false;
        node = node->children[idx];
    }
    return true;  // 错误！
}

// ✅ 正确
bool search(string word) {
    TrieNode* node = root;
    for (char c : word) {
        int idx = c - 'a';
        if (node->children[idx] == nullptr) return false;
        node = node->children[idx];
    }
    return node->isEnd;  // 必须检查
}
```

### 2. 节点未初始化

```cpp
// ❌ 错误：创建节点后未初始化
TrieNode* node = new TrieNode();
// 可能导致children数组有垃圾值

// ✅ 正确：在构造函数中初始化
TrieNode() {
    for (int i = 0; i < 26; i++) {
        children[i] = nullptr;
    }
    isEnd = false;
}
```

### 3. 删除操作内存泄漏

```cpp
// ❌ 错误：删除节点时未释放内存
node->children[idx] = nullptr;

// ✅ 正确：先释放内存
delete node->children[idx];
node->children[idx] = nullptr;
```

### 4. 01字典树位运算错误

```cpp
// ❌ 错误：位运算优先级问题
int bit = num >> i & 1;  // 错误！& 优先级高于 >>

// ✅ 正确：加括号
int bit = (num >> i) & 1;
```

---

## 综合应用示例

### 示例1：单词替换（LeetCode 648）

```cpp
class Solution {
private:
    struct TrieNode {
        TrieNode* children[26];
        bool isEnd;
        string word;

        TrieNode() {
            for (int i = 0; i < 26; i++) {
                children[i] = nullptr;
            }
            isEnd = false;
        }
    };

    TrieNode* root;

    string findRoot(string& word) {
        TrieNode* node = root;
        string prefix = "";

        for (char c : word) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                return word;  // 没有前缀，返回原词
            }

            prefix += c;
            node = node->children[idx];

            if (node->isEnd) {
                return prefix;  // 找到最短前缀
            }
        }

        return word;
    }

public:
    string replaceWords(vector<string>& dictionary, string sentence) {
        root = new TrieNode();

        // 构建字典树
        for (string& word : dictionary) {
            TrieNode* node = root;
            for (char c : word) {
                int idx = c - 'a';
                if (node->children[idx] == nullptr) {
                    node->children[idx] = new TrieNode();
                }
                node = node->children[idx];
            }
            node->isEnd = true;
        }

        // 处理句子
        string result = "";
        string word = "";

        for (int i = 0; i <= sentence.size(); i++) {
            if (i == sentence.size() || sentence[i] == ' ') {
                if (!word.empty()) {
                    if (!result.empty()) result += " ";
                    result += findRoot(word);
                    word = "";
                }
            } else {
                word += sentence[i];
            }
        }

        return result;
    }
};
```

### 示例2：键值映射（LeetCode 677）

```cpp
class MapSum {
private:
    struct TrieNode {
        TrieNode* children[26];
        int value;

        TrieNode() {
            for (int i = 0; i < 26; i++) {
                children[i] = nullptr;
            }
            value = 0;
        }
    };

    TrieNode* root;
    unordered_map<string, int> map;  // 记录原值

public:
    MapSum() {
        root = new TrieNode();
    }

    void insert(string key, int val) {
        int delta = val - map[key];
        map[key] = val;

        TrieNode* node = root;
        for (char c : key) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                node->children[idx] = new TrieNode();
            }
            node = node->children[idx];
            node->value += delta;
        }
    }

    int sum(string prefix) {
        TrieNode* node = root;
        for (char c : prefix) {
            int idx = c - 'a';
            if (node->children[idx] == nullptr) {
                return 0;
            }
            node = node->children[idx];
        }
        return node->value;
    }
};
```

### 示例3：最大异或值（带限制）

```cpp
class Solution {
public:
    vector<int> maximizeXor(vector<int>& nums, vector<vector<int>>& queries) {
        // 按最大值排序
        sort(nums.begin(), nums.end());

        vector<array<int, 3>> sortedQueries;
        for (int i = 0; i < queries.size(); i++) {
            sortedQueries.push_back({queries[i][1], queries[i][0], i});
        }
        sort(sortedQueries.begin(), sortedQueries.end());

        vector<int> result(queries.size(), -1);
        TrieNode* root = new TrieNode();
        int idx = 0;

        for (auto& q : sortedQueries) {
            int maxVal = q[0];
            int target = q[1];
            int queryIdx = q[2];

            // 插入所有小于等于maxVal的数
            while (idx < nums.size() && nums[idx] <= maxVal) {
                insert(root, nums[idx]);
                idx++;
            }

            // 查询
            if (idx > 0) {
                result[queryIdx] = findMaxXor(root, target);
            }
        }

        return result;
    }

private:
    struct TrieNode {
        TrieNode* children[2];
        TrieNode() {
            children[0] = nullptr;
            children[1] = nullptr;
        }
    };

    void insert(TrieNode* root, int num) {
        TrieNode* node = root;
        for (int i = 30; i >= 0; i--) {
            int bit = (num >> i) & 1;
            if (node->children[bit] == nullptr) {
                node->children[bit] = new TrieNode();
            }
            node = node->children[bit];
        }
    }

    int findMaxXor(TrieNode* root, int num) {
        TrieNode* node = root;
        int maxXor = 0;

        for (int i = 30; i >= 0; i--) {
            int bit = (num >> i) & 1;
            int oppositeBit = 1 - bit;

            if (node->children[oppositeBit] != nullptr) {
                maxXor |= (1 << i);
                node = node->children[oppositeBit];
            } else {
                node = node->children[bit];
            }
        }

        return maxXor;
    }
};
```

---

## 课后作业

### 必做题

1. **LeetCode 208：实现 Trie（前缀树）**
   - 题目链接：https://leetcode.cn/problems/implement-trie-prefix-tree/
   - 难度：中等
   - 知识点：字典树基础操作

2. **LeetCode 211：添加与搜索单词**
   - 题目链接：https://leetcode.cn/problems/design-add-and-search-words-data-structure/
   - 难度：中等
   - 知识点：字典树、通配符搜索

3. **LeetCode 421：数组中两个数的最大异或值**
   - 题目链接：https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/
   - 难度：中等
   - 知识点：01字典树

### 选做题

1. **LeetCode 648：单词替换**
   - 题目链接：https://leetcode.cn/problems/replace-words/
   - 难度：中等
   - 知识点：字典树应用

2. **LeetCode 677：键值映射**
   - 题目链接：https://leetcode.cn/problems/map-sum-pairs/
   - 难度：中等
   - 知识点：字典树、前缀统计

3. **LeetCode 1707：与数组中元素的最大异或值**
   - 题目链接：https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/
   - 难度：困难
   - 知识点：01字典树、离线查询

### 挑战题

1. **LeetCode 212：单词搜索 II**
   - 题目链接：https://leetcode.cn/problems/word-search-ii/
   - 难度：困难
   - 知识点：字典树、DFS、回溯

2. **P2922：[USACO08DEC] Secret Message G**
   - 题目链接：https://www.luogu.com.cn/problem/P2922
   - 难度：普及+/提高
   - 知识点：字典树、前缀匹配

---

## 重点记忆

### 1. 核心概念速记表

| 概念 | 要点 |
|------|------|
| 字典树定义 | 利用公共前缀的树形结构 |
| 时间复杂度 | O(m)，m为字符串长度 |
| 空间复杂度 | O(n×m×字符集大小) |
| 核心操作 | 插入、查找、前缀匹配 |
| 关键标记 | isEnd（区分前缀和完整单词） |
| 01字典树 | 用于异或问题，贪心选择相反位 |

### 2. 节点设计选择

```
小字符集（26个字母） → 数组实现
大字符集（Unicode）  → 哈希表实现
静态字典           → 双数组Trie
动态更新           → 普通Trie
```

### 3. 操作对比

| 操作 | 是否检查isEnd | 返回条件 |
|------|--------------|---------|
| 精确查找 | 是 | node->isEnd |
| 前缀查找 | 否 | 路径存在即可 |
| 插入 | 设置 | 设置isEnd=true |
| 删除 | 检查 | 无子节点且非其他单词前缀 |

### 4. 01字典树要点

```cpp
// 关键模板
for (int i = 30; i >= 0; i--) {  // 从高位到低位
    int bit = (num >> i) & 1;     // 取第i位
    int oppositeBit = 1 - bit;    // 相反的位

    // 贪心：优先选择相反位
    if (node->children[oppositeBit] != nullptr) {
        maxXor |= (1 << i);
        node = node->children[oppositeBit];
    } else {
        node = node->children[bit];
    }
}
```

### 5. 常见陷阱

1. **精确查找忘记检查isEnd** → 导致前缀也被认为是单词
2. **节点未初始化** → 导致未定义行为
3. **删除时未释放内存** → 内存泄漏
4. **位运算优先级错误** → 使用括号明确优先级
5. **字符索引计算错误** → 确保 `c - 'a'` 在[0, 25]范围内

---

## 学习建议

1. **理解结构**：画图理解字典树的树形结构
2. **动手实现**：从零实现一个完整的字典树
3. **对比分析**：对比数组和哈希表两种实现方式
4. **掌握应用**：熟练掌握前缀匹配和01字典树
5. **练习题目**：多做LeetCode相关题目

---

**下节预告：** 第66课将学习二叉搜索树进阶，包括AVL树和红黑树的基本概念。
