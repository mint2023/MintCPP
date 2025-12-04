# 第37课：stack、queue与priority_queue - 学习笔记

## 核心概念

### 1. 容器适配器

**容器适配器（Container Adapter）**是基于其他容器实现的特殊容器：
- stack：基于deque或vector实现
- queue：基于deque或list实现
- priority_queue：基于vector实现的堆

**特点：**
- 提供受限的接口
- 不支持迭代器
- 不能直接遍历（需要逐个弹出）

### 2. stack（栈）

**后进先出（LIFO - Last In First Out）**

```
栈顶 →  | 5 |
        | 3 |
        | 1 |
栈底    +---+
```

**应用场景：**
- 括号匹配
- 表达式求值
- 函数调用栈
- 深度优先搜索（DFS）
- 浏览器后退功能

### 3. queue（队列）

**先进先出（FIFO - First In First Out）**

```
队首 ← | 1 | 3 | 5 | ← 队尾
```

**应用场景：**
- 广度优先搜索（BFS）
- 任务调度
- 消息队列
- 约瑟夫环问题

### 4. priority_queue（优先队列）

**基于堆实现的自动排序队列**
- 默认大根堆，top()返回最大元素
- 插入和删除O(log n)
- 不支持遍历（只能访问堆顶）

**应用场景：**
- TopK问题
- 中位数维护
- 任务优先级调度
- 合并K个有序链表
- 最短路径算法（Dijkstra）

## 关键代码示例

### 1. stack基本操作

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
cout << st.size() << endl;

// 判空
if (!st.empty()) {
    cout << "栈非空" << endl;
}

// 遍历栈（会清空）
while (!st.empty()) {
    cout << st.top() << " ";
    st.pop();
}
```

### 2. queue基本操作

```cpp
#include <queue>
using namespace std;

queue<int> q;

// 入队
q.push(1);
q.push(3);
q.push(5);

// 查看队首和队尾
cout << q.front() << endl;  // 1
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

### 3. deque基本操作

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

### 4. priority_queue基本操作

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

// 大小和判空
cout << pq.size() << endl;
cout << pq.empty() << endl;

// 遍历（会清空）
while (!pq.empty()) {
    cout << pq.top() << " ";
    pq.pop();
}
// 输出: 3 2 1
```

### 5. 小根堆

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

### 6. 自定义比较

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

// 使用lambda
auto cmp = [](Point a, Point b) {
    return a.x + a.y < b.x + b.y;
};
priority_queue<Point, vector<Point>, decltype(cmp)> pq2(cmp);
```

## 常见错误

### 1. 访问空容器

```cpp
stack<int> st;

// 错误：访问空栈
// cout << st.top() << endl;  // 未定义行为

// 正确做法：先判空
if (!st.empty()) {
    cout << st.top() << endl;
}
```

### 2. pop不返回值

```cpp
stack<int> st;
st.push(10);

// 错误：pop不返回值
// int x = st.pop();  // 编译错误

// 正确做法：先top再pop
int x = st.top();
st.pop();
```

### 3. priority_queue的比较函数

```cpp
// 错误：想要小根堆但写成了大根堆
struct Compare {
    bool operator()(int a, int b) {
        return a > b;  // 这样是大根堆，不是小根堆
    }
};

// 正确：小根堆的比较函数
struct Compare {
    bool operator()(int a, int b) {
        return a < b;  // 或直接用 greater<int>
    }
};
```

### 4. 尝试遍历容器适配器

```cpp
stack<int> st;
st.push(1);
st.push(2);
st.push(3);

// 错误：不支持迭代器
// for (auto it = st.begin(); it != st.end(); it++) {
//     cout << *it << " ";
// }

// 正确做法：逐个弹出
while (!st.empty()) {
    cout << st.top() << " ";
    st.pop();
}
```

## 示例程序

### 示例1：有效的括号

```cpp
#include <iostream>
#include <stack>
#include <string>
using namespace std;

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

int main() {
    string s1 = "()[]{}";
    string s2 = "([)]";

    cout << s1 << ": " << (isValid(s1) ? "有效" : "无效") << endl;
    cout << s2 << ": " << (isValid(s2) ? "有效" : "无效") << endl;

    return 0;
}
```

### 示例2：约瑟夫环问题

```cpp
#include <iostream>
#include <queue>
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

### 示例3：用栈实现队列

```cpp
#include <iostream>
#include <stack>
using namespace std;

class MyQueue {
private:
    stack<int> inStack;   // 入队栈
    stack<int> outStack;  // 出队栈

    void in2out() {
        while (!inStack.empty()) {
            outStack.push(inStack.top());
            inStack.pop();
        }
    }

public:
    void push(int x) {
        inStack.push(x);
    }

    int pop() {
        if (outStack.empty()) {
            in2out();
        }
        int x = outStack.top();
        outStack.pop();
        return x;
    }

    int peek() {
        if (outStack.empty()) {
            in2out();
        }
        return outStack.top();
    }

    bool empty() {
        return inStack.empty() && outStack.empty();
    }
};

int main() {
    MyQueue q;
    q.push(1);
    q.push(2);
    cout << q.peek() << endl;  // 1
    cout << q.pop() << endl;   // 1
    cout << q.empty() << endl; // 0

    return 0;
}
```

### 示例4：最小的K个数

```cpp
#include <iostream>
#include <vector>
#include <queue>
using namespace std;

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

int main() {
    vector<int> arr = {3, 2, 1, 5, 6, 4};
    int k = 2;

    vector<int> result = getLeastNumbers(arr, k);

    cout << "最小的" << k << "个数: ";
    for (int num : result) {
        cout << num << " ";
    }
    cout << endl;

    return 0;
}
```

### 示例5：数据流的中位数

```cpp
#include <iostream>
#include <queue>
using namespace std;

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

int main() {
    MedianFinder mf;
    mf.addNum(1);
    mf.addNum(2);
    cout << "中位数: " << mf.findMedian() << endl;  // 1.5
    mf.addNum(3);
    cout << "中位数: " << mf.findMedian() << endl;  // 2

    return 0;
}
```

## 课后作业

### 必做题

1. **有效的括号（LeetCode 20）**
   - 题目链接：https://leetcode.cn/problems/valid-parentheses/
   - 难度：简单
   - 知识点：stack、括号匹配

2. **用栈实现队列（LeetCode 232）**
   - 题目链接：https://leetcode.cn/problems/implement-queue-using-stacks/
   - 难度：简单
   - 知识点：stack、队列模拟

3. **用队列实现栈（LeetCode 225）**
   - 题目链接：https://leetcode.cn/problems/implement-stack-using-queues/
   - 难度：简单
   - 知识点：queue、栈模拟

### 选做题

1. **最小栈（LeetCode 155）**
   - 题目链接：https://leetcode.cn/problems/min-stack/
   - 难度：中等
   - 知识点：stack、辅助栈

2. **滑动窗口最大值（LeetCode 239）**
   - 题目链接：https://leetcode.cn/problems/sliding-window-maximum/
   - 难度：困难
   - 知识点：deque、单调队列

3. **前K个高频元素（LeetCode 347）**
   - 题目链接：https://leetcode.cn/problems/top-k-frequent-elements/
   - 难度：中等
   - 知识点：priority_queue、TopK问题

### 挑战题

1. **数据流的中位数（LeetCode 295）**
   - 题目链接：https://leetcode.cn/problems/find-median-from-data-stream/
   - 难度：困难
   - 知识点：两个堆维护中位数

2. **接雨水（LeetCode 42）**
   - 题目链接：https://leetcode.cn/problems/trapping-rain-water/
   - 难度：困难
   - 知识点：stack、单调栈

3. **柱状图中最大的矩形（LeetCode 84）**
   - 题目链接：https://leetcode.cn/problems/largest-rectangle-in-histogram/
   - 难度：困难
   - 知识点：stack、单调栈

## 重点记忆

### 容器适配器操作时间复杂度

| 操作 | stack | queue | priority_queue |
|------|-------|-------|----------------|
| push/pop | O(1) | O(1) | O(log n) |
| top/front | O(1) | O(1) | O(1) |
| size | O(1) | O(1) | O(1) |
| empty | O(1) | O(1) | O(1) |

### 容器选择对比

| 容器 | 特点 | 典型应用 |
|------|------|---------|
| stack | 后进先出 | 括号匹配、DFS、表达式求值 |
| queue | 先进先出 | BFS、任务调度、约瑟夫环 |
| deque | 双端队列 | 滑动窗口、单调队列 |
| priority_queue | 自动排序 | TopK、中位数、优先级调度 |

### 常用成员函数总结

```cpp
// stack
push(x)             // 入栈
pop()               // 出栈（无返回值）
top()               // 栈顶元素
size()              // 大小
empty()             // 是否为空

// queue
push(x)             // 入队
pop()               // 出队（无返回值）
front()             // 队首元素
back()              // 队尾元素
size()              // 大小
empty()             // 是否为空

// deque
push_back(x)        // 尾部入队
push_front(x)       // 头部入队
pop_back()          // 尾部出队
pop_front()         // 头部出队
front()             // 队首
back()              // 队尾
operator[]          // 随机访问

// priority_queue
push(x)             // 插入
pop()               // 删除堆顶（无返回值）
top()               // 堆顶元素
size()              // 大小
empty()             // 是否为空
```

### 堆的声明方式

```cpp
// 大根堆（默认）
priority_queue<int> maxHeap;

// 小根堆（方法1）
priority_queue<int, vector<int>, greater<int>> minHeap;

// 小根堆（方法2：存负数）
priority_queue<int> heap;  // 存-x，取出时取-top()

// 自定义比较
auto cmp = [](int a, int b) { return a > b; };
priority_queue<int, vector<int>, decltype(cmp)> pq(cmp);
```

### 使用建议

1. **需要LIFO用stack**
2. **需要FIFO用queue**
3. **需要双端操作用deque**
4. **需要自动排序用priority_queue**
5. **TopK问题用大小为K的堆**
6. **中位数用两个堆维护**

---

**下节预告：** 第38课将学习STL算法函数，掌握常用的算法操作。
