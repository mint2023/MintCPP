# 第36课：stack、queue与priority_queue

## 课程信息
- 课时：1课时
- 难度：基础
- 类型：STL容器适配器
- 目标：掌握栈、队列和优先队列的使用

## 教学目标
1. 理解栈的LIFO特性
2. 掌握stack的基本操作
3. 理解队列的FIFO特性
4. 掌握queue的基本操作
5. 理解优先队列（堆）的特性
6. 掌握priority_queue的使用

## 知识点清单
- stack栈操作
- queue队列操作
- deque双端队列
- priority_queue优先队列
- 容器适配器概念
- 实际应用场景

---

## 一、stack栈

### 1.1 什么是栈

**栈（Stack）**：后进先出（LIFO - Last In First Out）
- 只能在一端（栈顶）进行操作
- push：入栈
- pop：出栈
- top：查看栈顶元素

```
栈顶 →  | 5 |
        | 3 |
        | 1 |
栈底    +---+
```

### 1.2 stack基本操作

```cpp
#include <stack>
using namespace std;

stack<int> st;

// 入栈
st.push(1);
st.push(3);
st.push(5);

// 查看栈顶
cout << st.top() << endl;  // 5

// 出栈
st.pop();  // 删除栈顶元素（5）

// 大小
cout << st.size() << endl;  // 2

// 判空
if (!st.empty()) {
    cout << "栈非空" << endl;
}

// 遍历栈（需要清空）
while (!st.empty()) {
    cout << st.top() << " ";
    st.pop();
}
```

### 1.3 stack应用

```cpp
// 检查括号匹配
bool isValid(string s) {
    stack<char> st;

    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') {
            st.push(c);
        } else {
            if (st.empty()) return false;

            char top = st.top();
            if ((c == ')' && top == '(') ||
                (c == ']' && top == '[') ||
                (c == '}' && top == '{')) {
                st.pop();
            } else {
                return false;
            }
        }
    }

    return st.empty();
}
```

---

## 二、queue队列

### 2.1 什么是队列

**队列（Queue）**：先进先出（FIFO - First In First Out）
- 队尾入队
- 队首出队

```
队首 ← | 1 | 3 | 5 | ← 队尾
```

### 2.2 queue基本操作

```cpp
#include <queue>
using namespace std;

queue<int> q;

// 入队
q.push(1);
q.push(3);
q.push(5);

// 查看队首
cout << q.front() << endl;  // 1

// 查看队尾
cout << q.back() << endl;   // 5

// 出队
q.pop();  // 删除队首元素（1）

// 大小
cout << q.size() << endl;

// 判空
if (!q.empty()) {
    cout << "队列非空" << endl;
}

// 遍历队列
while (!q.empty()) {
    cout << q.front() << " ";
    q.pop();
}
```

### 2.3 queue应用（约瑟夫环问题）

**问题**：n个人围成一圈，从第1个人开始报数，每数到第m个人就出列，求最后剩下的人的编号。

```cpp
#include <queue>
#include <iostream>
using namespace std;

int josephus(int n, int m) {
    queue<int> q;

    // 初始化队列，编号从1到n
    for (int i = 1; i <= n; i++) {
        q.push(i);
    }

    while (q.size() > 1) {
        // 前m-1个人重新入队
        for (int i = 1; i < m; i++) {
            q.push(q.front());
            q.pop();
        }

        // 第m个人出队（淘汰）
        cout << "淘汰: " << q.front() << endl;
        q.pop();
    }

    return q.front();  // 最后剩下的人
}

int main() {
    int n = 7, m = 3;  // 7个人，数到3出列
    int winner = josephus(n, m);
    cout << "最后剩下: " << winner << endl;
    return 0;
}
```

---

## 三、deque双端队列

### 3.1 什么是deque

**deque（Double-Ended Queue）**：双端队列
- 可以在两端进行插入和删除
- 支持随机访问

```cpp
#include <deque>
using namespace std;

deque<int> dq;

// 尾部操作
dq.push_back(3);
dq.pop_back();

// 头部操作
dq.push_front(1);
dq.pop_front();

// 随机访问
dq[0] = 10;

// 插入和删除
dq.insert(dq.begin() + 1, 5);
dq.erase(dq.begin() + 1);

// 遍历
for (int x : dq) {
    cout << x << " ";
}
```

### 3.2 deque应用（滑动窗口最大值）

```cpp
// LeetCode 239
vector<int> maxSlidingWindow(vector<int>& nums, int k) {
    deque<int> dq;  // 存储索引
    vector<int> result;

    for (int i = 0; i < nums.size(); i++) {
        // 移除窗口外的元素
        if (!dq.empty() && dq.front() <= i - k) {
            dq.pop_front();
        }

        // 移除比当前元素小的元素
        while (!dq.empty() && nums[dq.back()] < nums[i]) {
            dq.pop_back();
        }

        dq.push_back(i);

        if (i >= k - 1) {
            result.push_back(nums[dq.front()]);
        }
    }

    return result;
}
```

---

## 四、priority_queue优先队列

### 4.1 什么是优先队列

**priority_queue**：优先队列（堆）
- 自动排序
- 队首始终是最大（或最小）元素
- 基于堆实现
- 插入和删除：O(log n)

### 4.2 priority_queue基本操作

```cpp
#include <queue>
using namespace std;

// 大根堆（默认）
priority_queue<int> pq;

// 插入元素
pq.push(3);
pq.push(1);
pq.push(5);
pq.push(2);

// 查看堆顶（最大元素）
cout << pq.top() << endl;  // 5

// 删除堆顶
pq.pop();  // 删除5

// 大小
cout << pq.size() << endl;

// 判空
if (!pq.empty()) {
    cout << "优先队列非空" << endl;
}

// 遍历（会清空）
while (!pq.empty()) {
    cout << pq.top() << " ";
    pq.pop();
}
// 输出: 3 2 1
```

### 4.3 小根堆

```cpp
// 方法1：使用greater
priority_queue<int, vector<int>, greater<int>> minHeap;

minHeap.push(3);
minHeap.push(1);
minHeap.push(5);

cout << minHeap.top() << endl;  // 1（最小元素）

// 方法2：取负数
priority_queue<int> maxHeap;
maxHeap.push(-3);
maxHeap.push(-1);
maxHeap.push(-5);

cout << -maxHeap.top() << endl;  // 1
```

### 4.4 自定义比较

```cpp
struct Point {
    int x, y;
    bool operator<(const Point& other) const {
        return x + y < other.x + other.y;  // 按坐标和排序
    }
};

priority_queue<Point> pq;
pq.push({1, 2});
pq.push({3, 4});
pq.push({0, 1});

// 也可以使用lambda
auto cmp = [](Point a, Point b) {
    return a.x + a.y < b.x + b.y;
};
priority_queue<Point, vector<Point>, decltype(cmp)> pq2(cmp);
```

---

## 五、实战应用

### 5.1 例题：最小的K个数

```cpp
// 剑指Offer 40
vector<int> getLeastNumbers(vector<int>& arr, int k) {
    priority_queue<int> maxHeap;  // 大根堆

    for (int num : arr) {
        maxHeap.push(num);
        if (maxHeap.size() > k) {
            maxHeap.pop();  // 删除最大值
        }
    }

    vector<int> result;
    while (!maxHeap.empty()) {
        result.push_back(maxHeap.top());
        maxHeap.pop();
    }

    return result;
}
```

### 5.2 例题：数据流中的中位数

```cpp
// LeetCode 295
class MedianFinder {
private:
    priority_queue<int> maxHeap;  // 存储较小的一半
    priority_queue<int, vector<int>, greater<int>> minHeap;  // 较大的一半

public:
    void addNum(int num) {
        if (maxHeap.empty() || num <= maxHeap.top()) {
            maxHeap.push(num);
        } else {
            minHeap.push(num);
        }

        // 平衡两个堆的大小
        if (maxHeap.size() > minHeap.size() + 1) {
            minHeap.push(maxHeap.top());
            maxHeap.pop();
        } else if (minHeap.size() > maxHeap.size()) {
            maxHeap.push(minHeap.top());
            minHeap.pop();
        }
    }

    double findMedian() {
        if (maxHeap.size() == minHeap.size()) {
            return (maxHeap.top() + minHeap.top()) / 2.0;
        } else {
            return maxHeap.top();
        }
    }
};
```

### 5.3 例题：前K个高频元素

```cpp
// LeetCode 347
vector<int> topKFrequent(vector<int>& nums, int k) {
    unordered_map<int, int> count;
    for (int num : nums) {
        count[num]++;
    }

    auto cmp = [](pair<int,int> a, pair<int,int> b) {
        return a.second > b.second;  // 小根堆（按频率）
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
```

---

## 六、容器对比

| 容器 | 特点 | 操作 | 时间复杂度 |
|------|------|------|-----------|
| stack | LIFO | push/pop/top | O(1) |
| queue | FIFO | push/pop/front | O(1) |
| deque | 双端 | push/pop两端 | O(1) |
| priority_queue | 有序 | push/pop/top | O(log n) |

---

## 七、课堂练习

### 练习1：用栈实现队列
使用两个栈实现队列功能。

### 练习2：用队列实现栈
使用两个队列实现栈功能。

### 练习3：滑动窗口最大值
使用deque解决滑动窗口问题。

---

## 八、作业

### 基础题
1. 有效的括号（LeetCode 20）
2. 用栈实现队列（LeetCode 232）
3. 用队列实现栈（LeetCode 225）

### 进阶题
1. 最小栈（LeetCode 155）
2. 滑动窗口最大值（LeetCode 239）
3. 前K个高频元素（LeetCode 347）

### 挑战题
1. 数据流的中位数（LeetCode 295）
2. 接雨水（LeetCode 42）
3. 柱状图中最大的矩形（LeetCode 84）

---

**下节预告：** 第32课将学习STL算法函数。
