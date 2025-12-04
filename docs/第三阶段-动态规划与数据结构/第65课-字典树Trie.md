# 第65课：字典树Trie

## 课程信息
- 课时：2课时
- 难度：中等
- 类型：数据结构
- 目标：掌握字典树的原理和基本应用

## 教学目标
1. 理解字典树（Trie）的基本原理
2. 掌握字典树的节点设计
3. 掌握插入、查找和删除操作
4. 理解前缀匹配的应用
5. 掌握01字典树解决异或问题
6. 能够应用字典树解决实际问题

## 知识点清单
- 字典树的基本概念
- 字典树节点结构设计
- 插入操作
- 查找操作（精确查找、前缀查找）
- 删除操作
- 字典树应用（单词搜索、自动补全、最长公共前缀）
- 01字典树（异或最大值问题）

---

## 一、字典树的基本概念

### 1.1 什么是字典树

**字典树（Trie Tree）**：又称前缀树（Prefix Tree），是一种用于快速检索字符串集合的树形数据结构。

**名称来源：**
- Trie来自单词retrieval（检索）
- 读音：/triː/（tree）或/traɪ/（try）

**核心思想：**
- 利用字符串的公共前缀来减少查询时间
- 最大限度地减少无谓的字符串比较

### 1.2 字典树的特点

**优点：**
1. 查找效率高：O(m)，m为字符串长度
2. 不需要哈希函数，没有哈希冲突
3. 支持前缀匹配
4. 按字典序排序

**缺点：**
1. 空间消耗大（可用压缩优化）
2. 对于单个字符串的查找，不如哈希表

**典型应用场景：**
- 搜索引擎的关键词提示
- 输入法的词汇联想
- IP路由表（最长前缀匹配）
- 拼写检查
- 字符串统计

### 1.3 字典树结构示例

以字符串集合 {"cat", "car", "card", "care", "dog", "door"} 为例：

```
        root
       /    \
      c      d
      |      |
      a      o
     / \     |
    t   r    o
        |    |
        d    r
        |
        e
```

**关键观察：**
- 每个节点代表一个字符
- 从根到某节点的路径构成一个前缀
- 标记节点表示一个完整单词的结束

---

## 二、字典树的实现

### 2.1 节点结构设计

**方法一：数组实现（适合小字符集）**

```cpp
struct TrieNode {
    TrieNode* children[26];  // 26个小写字母
    bool isEnd;              // 是否为单词结尾

    TrieNode() {
        for (int i = 0; i < 26; i++) {
            children[i] = nullptr;
        }
        isEnd = false;
    }
};
```

**方法二：哈希表实现（适合大字符集）**

```cpp
struct TrieNode {
    unordered_map<char, TrieNode*> children;
    bool isEnd;

    TrieNode() {
        isEnd = false;
    }
};
```

**方法三：静态数组实现（高效，省空间）**

```cpp
const int MAXN = 100000;  // 最大节点数
int trie[MAXN][26];       // trie[i][j]表示节点i的第j个子节点的编号
bool isEnd[MAXN];         // isEnd[i]表示节点i是否为单词结尾
int cnt = 0;              // 节点计数器
```

### 2.2 基本字典树类

```cpp
class Trie {
private:
    struct TrieNode {
        TrieNode* children[26];
        bool isEnd;
        int count;  // 以该节点为结尾的单词数量

        TrieNode() {
            for (int i = 0; i < 26; i++) {
                children[i] = nullptr;
            }
            isEnd = false;
            count = 0;
        }
    };

    TrieNode* root;

public:
    Trie() {
        root = new TrieNode();
    }
};
```

---

## 三、字典树的基本操作

### 3.1 插入操作

**题目描述：**
实现字典树的插入功能，将一个单词加入到字典树中。给定一个单词word（仅包含小写字母），将其插入到字典树中。如果单词已存在，将其出现次数加1。

**算法思路：**
1. 从根节点开始
2. 对于字符串的每个字符，检查对应子节点是否存在
3. 如果不存在，创建新节点
4. 移动到下一个节点
5. 字符串结束时，标记当前节点为单词结尾

**代码实现：**

```cpp
void insert(string word) {
    TrieNode* node = root;

    for (char c : word) {
        int idx = c - 'a';

        // 如果子节点不存在，创建新节点
        if (node->children[idx] == nullptr) {
            node->children[idx] = new TrieNode();
        }

        // 移动到子节点
        node = node->children[idx];
    }

    // 标记单词结尾
    node->isEnd = true;
    node->count++;
}
```

**时间复杂度：** O(m)，m为字符串长度
**空间复杂度：** O(m)，最坏情况下需要创建m个新节点

### 3.2 精确查找

**题目描述：**
查找一个单词是否在字典树中。给定一个单词word，判断它是否完整地存在于字典树中（不仅是前缀）。

**代码实现：**

```cpp
bool search(string word) {
    TrieNode* node = root;

    for (char c : word) {
        int idx = c - 'a';

        // 如果子节点不存在，返回false
        if (node->children[idx] == nullptr) {
            return false;
        }

        // 移动到子节点
        node = node->children[idx];
    }

    // 检查是否为单词结尾
    return node->isEnd;
}
```

**时间复杂度：** O(m)

### 3.3 前缀查找

**题目描述：**
判断字典树中是否存在以给定字符串为前缀的单词。给定前缀prefix，判断是否有单词以该前缀开始。

**代码实现：**

```cpp
bool startsWith(string prefix) {
    TrieNode* node = root;

    for (char c : prefix) {
        int idx = c - 'a';

        // 如果子节点不存在，返回false
        if (node->children[idx] == nullptr) {
            return false;
        }

        // 移动到子节点
        node = node->children[idx];
    }

    // 只要路径存在即可，不需要是单词结尾
    return true;
}
```

**时间复杂度：** O(m)

### 3.4 删除操作

**题目描述：**
从字典树中删除一个单词。给定一个单词word，从字典树中删除它。如果删除后某些节点不再被其他单词使用，也应一并删除。

**代码实现：**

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
                return false;  // 有子节点，不能删除
            }
        }
        return true;  // 可以删除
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

void deleteWord(string word) {
    remove(root, word, 0);
}
```

---

## 四、字典树的应用

### 4.1 单词搜索（支持通配符）

**题目描述：**
实现一个支持添加单词和搜索单词的数据结构，搜索单词时可以使用'.'作为通配符，匹配任意一个字符。例如，添加"bad", "dad", "mad"后，搜索".ad"应返回true，搜索"b.."也应返回true。

**代码实现：**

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

### 4.2 最长公共前缀

**题目描述：**
找出字符串数组中所有字符串的最长公共前缀。如果不存在公共前缀，返回空字符串""。例如，输入["flower","flow","flight"]，输出"fl"。

**代码实现：**

```cpp
string longestCommonPrefix(vector<string>& strs) {
    if (strs.empty()) return "";

    // 构建字典树
    Trie trie;
    for (string& s : strs) {
        trie.insert(s);
    }

    // 从根节点开始查找
    string result = "";
    TrieNode* node = trie.root;

    while (true) {
        // 统计非空子节点数量
        int count = 0;
        int nextIdx = -1;

        for (int i = 0; i < 26; i++) {
            if (node->children[i] != nullptr) {
                count++;
                nextIdx = i;
            }
        }

        // 如果有多个子节点或到达单词结尾，停止
        if (count != 1 || node->isEnd) {
            break;
        }

        // 只有一个子节点，继续
        result += (char)('a' + nextIdx);
        node = node->children[nextIdx];
    }

    return result;
}
```

### 4.3 自动补全

**题目描述：**
实现搜索引擎的自动补全功能。给定一个前缀字符串，返回字典中所有以该前缀开始的单词。例如，字典中有["apple", "application", "apply", "banana"]，给定前缀"app"，应返回["apple", "application", "apply"]。

**代码实现：**

```cpp
class AutoComplete {
private:
    struct TrieNode {
        TrieNode* children[26];
        bool isEnd;
        string word;  // 存储完整单词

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
                return result;  // 前缀不存在
            }
            node = node->children[idx];
        }

        // 收集所有以该前缀开始的单词
        collectWords(node, result);
        return result;
    }
};
```

### 4.4 单词计数

**题目描述：**
实现一个数据结构，支持添加单词和统计某个前缀出现的次数。添加单词时需要记录，查询时返回以给定前缀开始的单词总数。

**代码实现：**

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
            node->prefixCount++;  // 增加前缀计数
        }
        node->wordCount++;  // 增加单词计数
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

## 五、01字典树（异或问题）

### 5.1 01字典树基本原理

**应用场景：**
- 求异或最大值
- 求异或最小值
- 异或和相关问题

**核心思想：**
- 将数字的二进制表示插入字典树
- 每个节点只有0和1两个子节点
- 贪心策略：尽量选择相反的位

### 5.2 数组中两个数的最大异或值

**题目描述：**
给定一个整数数组nums，找出数组中两个数的最大异或值。例如，输入nums = [3,10,5,25,2,8]，输出28（25 ^ 5 = 28）。

**代码实现：**

```cpp
class Solution {
private:
    struct TrieNode {
        TrieNode* children[2];  // 0和1两个子节点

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

### 5.3 最大异或和（区间查询）

**题目描述：**
给定一个数组arr和一个整数m，对于查询[l, r]，返回max(arr[i] XOR arr[j])，其中l <= i, j <= r。

**代码实现：**

```cpp
class MaxXorQuery {
private:
    struct TrieNode {
        TrieNode* children[2];

        TrieNode() {
            children[0] = nullptr;
            children[1] = nullptr;
        }
    };

public:
    vector<int> maximizeXor(vector<int>& nums, vector<vector<int>>& queries) {
        // 按最大值排序nums和queries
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

## 六、字典树的优化

### 6.1 压缩字典树（Radix Tree）

**优化思想：**
- 合并只有一个子节点的节点
- 减少空间消耗

```cpp
struct RadixNode {
    unordered_map<string, RadixNode*> children;
    bool isEnd;
    string edgeLabel;  // 边上的字符串
};
```

### 6.2 双数组字典树（Double-Array Trie）

**优化目标：**
- 减少指针开销
- 提高缓存命中率

**适用场景：**
- 静态字典
- 内存受限环境

---

## 七、复杂度分析

### 7.1 时间复杂度

| 操作 | 时间复杂度 | 说明 |
|------|-----------|------|
| 插入 | O(m) | m为字符串长度 |
| 精确查找 | O(m) | m为字符串长度 |
| 前缀查找 | O(m) | m为前缀长度 |
| 删除 | O(m) | m为字符串长度 |

### 7.2 空间复杂度

**最坏情况：** O(n × m × |Σ|)
- n：字符串数量
- m：平均字符串长度
- |Σ|：字符集大小

**实际情况：** 由于公共前缀的存在，空间开销远小于最坏情况

---

## 八、课堂练习

### 练习1：实现基本字典树
实现一个字典树，支持插入、查找和前缀查找操作。

```cpp
// 测试用例
Trie trie;
trie.insert("apple");
trie.search("apple");   // true
trie.search("app");     // false
trie.startsWith("app"); // true
trie.insert("app");
trie.search("app");     // true
```

### 练习2：单词替换
给定一个词典和一个句子，将句子中所有能在词典中找到前缀的单词替换为该前缀。

**输入：**
```
dictionary = ["cat", "bat", "rat"]
sentence = "the cattle was rattled by the battery"
```

**输出：**
```
"the cat was rat by the bat"
```

### 练习3：键值映射
实现一个MapSum类，支持插入键值对和查询前缀对应的值的总和。

```cpp
MapSum mapSum;
mapSum.insert("apple", 3);
mapSum.sum("ap");  // 返回3
mapSum.insert("app", 2);
mapSum.sum("ap");  // 返回5
```

---

## 九、课后作业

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

## 十、本课总结

### 重点回顾

1. **字典树的核心思想**
   - 利用字符串公共前缀减少比较
   - 空间换时间

2. **基本操作**
   - 插入：O(m)
   - 查找：O(m)
   - 前缀匹配：O(m)

3. **01字典树**
   - 用于处理异或问题
   - 贪心策略：选择相反的位

4. **应用场景**
   - 自动补全
   - 拼写检查
   - IP路由
   - 异或最值

### 学习建议

1. 理解字典树的树形结构
2. 掌握节点设计的不同方法
3. 熟练实现基本操作
4. 理解01字典树的贪心思想
5. 多做练习题加深理解

---

**下节预告：** 第66课将学习二叉搜索树进阶，包括AVL树和红黑树的基本概念。
