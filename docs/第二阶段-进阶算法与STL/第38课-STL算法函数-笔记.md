# 第38课：STL算法函数 - 学习笔记

## 核心概念

### 1. STL算法库概述

STL（Standard Template Library）提供了一系列强大的算法函数，这些函数都定义在`<algorithm>`和`<numeric>`头文件中。使用STL算法可以：
- 提高代码效率
- 减少手写循环
- 提高代码可读性
- 避免常见错误

### 2. 算法分类

| 分类 | 主要函数 | 头文件 |
|------|---------|--------|
| 排序 | sort、stable_sort、partial_sort | `<algorithm>` |
| 查找 | find、binary_search、lower_bound、upper_bound | `<algorithm>` |
| 排列 | next_permutation、prev_permutation | `<algorithm>` |
| 序列操作 | reverse、rotate、unique | `<algorithm>` |
| 统计 | count、count_if | `<algorithm>` |
| 数值运算 | accumulate、partial_sum、iota | `<numeric>` |
| 最值 | min、max、min_element、max_element | `<algorithm>` |

## 关键代码示例

### 1. 排序算法

```cpp
#include <algorithm>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {3, 1, 4, 1, 5, 9, 2, 6};

    // 升序排序
    sort(v.begin(), v.end());

    // 降序排序
    sort(v.begin(), v.end(), greater<int>());

    // 自定义排序（lambda）
    sort(v.begin(), v.end(), [](int a, int b) {
        return a > b;
    });

    // 稳定排序
    stable_sort(v.begin(), v.end());

    return 0;
}
```

### 2. 二分查找

```cpp
#include <algorithm>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {1, 2, 2, 2, 3, 4, 5};

    // 判断元素是否存在
    bool found = binary_search(v.begin(), v.end(), 2);

    // 第一个 >= x 的位置
    auto it1 = lower_bound(v.begin(), v.end(), 2);

    // 第一个 > x 的位置
    auto it2 = upper_bound(v.begin(), v.end(), 2);

    // 统计元素出现次数
    int count = upper_bound(v.begin(), v.end(), 2) -
                lower_bound(v.begin(), v.end(), 2);

    return 0;
}
```

### 3. 排列生成

```cpp
#include <algorithm>
#include <vector>
#include <iostream>
using namespace std;

int main() {
    vector<int> v = {1, 2, 3};

    // 生成所有排列
    do {
        for (int x : v) cout << x << " ";
        cout << endl;
    } while (next_permutation(v.begin(), v.end()));

    return 0;
}
```

### 4. 序列操作

```cpp
#include <algorithm>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {1, 2, 3, 4, 5};

    // 反转
    reverse(v.begin(), v.end());

    // 旋转
    rotate(v.begin(), v.begin() + 2, v.end());

    // 去重（需要先排序）
    v = {1, 1, 2, 2, 3, 3};
    v.erase(unique(v.begin(), v.end()), v.end());

    return 0;
}
```

### 5. 查找与统计

```cpp
#include <algorithm>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {1, 2, 2, 3, 2, 4};

    // 查找元素
    auto it = find(v.begin(), v.end(), 3);

    // 条件查找（找第一个偶数）
    auto it2 = find_if(v.begin(), v.end(), [](int x) {
        return x % 2 == 0;
    });

    // 统计元素出现次数
    int cnt = count(v.begin(), v.end(), 2);

    // 统计满足条件的元素个数
    int evenCnt = count_if(v.begin(), v.end(), [](int x) {
        return x % 2 == 0;
    });

    return 0;
}
```

### 6. 数值算法

```cpp
#include <numeric>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {1, 2, 3, 4, 5};

    // 求和
    int sum = accumulate(v.begin(), v.end(), 0);

    // 求积
    int product = accumulate(v.begin(), v.end(), 1, multiplies<int>());

    // 前缀和
    vector<int> prefixSum(v.size());
    partial_sum(v.begin(), v.end(), prefixSum.begin());

    // 生成序列
    vector<int> seq(10);
    iota(seq.begin(), seq.end(), 0);  // 0-9

    return 0;
}
```

### 7. 最值函数

```cpp
#include <algorithm>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {3, 1, 4, 1, 5, 9};

    // 两个数的最值
    int minVal = min(3, 5);
    int maxVal = max(3, 5);

    // 多个数的最值
    int minVal2 = min({1, 3, 5, 2, 4});

    // 找最小元素
    auto minIt = min_element(v.begin(), v.end());

    // 找最大元素
    auto maxIt = max_element(v.begin(), v.end());

    // 同时找最小和最大
    auto [minIt2, maxIt2] = minmax_element(v.begin(), v.end());

    return 0;
}
```

### 8. lambda表达式

```cpp
#include <algorithm>
#include <vector>
using namespace std;

int main() {
    vector<int> v = {1, 2, 3, 4, 5};

    // 基本lambda
    auto lambda = [](int x) { return x * 2; };

    // 捕获变量（值捕获）
    int factor = 3;
    auto multiply = [factor](int x) { return x * factor; };

    // 引用捕获
    int count = 0;
    auto counter = [&count]() { count++; };

    // 在算法中使用
    sort(v.begin(), v.end(), [](int a, int b) {
        return a > b;
    });

    return 0;
}
```

## 常见错误

### 错误1：二分查找在无序序列上使用

```cpp
// 错误示例
vector<int> v = {3, 1, 4, 1, 5};
bool found = binary_search(v.begin(), v.end(), 4);  // 未排序，结果不可靠

// 正确做法
vector<int> v = {3, 1, 4, 1, 5};
sort(v.begin(), v.end());  // 先排序
bool found = binary_search(v.begin(), v.end(), 4);
```

### 错误2：unique后忘记erase

```cpp
// 错误示例
vector<int> v = {1, 1, 2, 2, 3, 3};
unique(v.begin(), v.end());  // 只是移动元素，没有删除

// 正确做法
vector<int> v = {1, 1, 2, 2, 3, 3};
v.erase(unique(v.begin(), v.end()), v.end());
```

### 错误3：lambda捕获方式错误

```cpp
// 错误示例
int count = 0;
auto counter = [count]() { count++; };  // 值捕获，无法修改外部变量

// 正确做法
int count = 0;
auto counter = [&count]() { count++; };  // 引用捕获
```

### 错误4：accumulate初始值类型错误

```cpp
// 错误示例
vector<double> v = {1.5, 2.5, 3.5};
int sum = accumulate(v.begin(), v.end(), 0);  // 初始值是int，结果丢失精度

// 正确做法
vector<double> v = {1.5, 2.5, 3.5};
double sum = accumulate(v.begin(), v.end(), 0.0);  // 初始值是double
```

## 示例程序

### 示例1：结构体多关键字排序

```cpp
#include <algorithm>
#include <vector>
#include <string>
#include <iostream>
using namespace std;

struct Student {
    string name;
    int chinese;
    int math;
    int english;

    int total() const {
        return chinese + math + english;
    }
};

int main() {
    vector<Student> students = {
        {"Alice", 90, 85, 88},
        {"Bob", 85, 90, 85},
        {"Charlie", 90, 85, 90}
    };

    // 按总分降序，总分相同按姓名升序
    sort(students.begin(), students.end(), [](const Student& a, const Student& b) {
        if (a.total() != b.total()) {
            return a.total() > b.total();
        }
        return a.name < b.name;
    });

    for (const auto& s : students) {
        cout << s.name << ": " << s.total() << endl;
    }

    return 0;
}
```

### 示例2：二分查找所有出现位置

```cpp
#include <algorithm>
#include <vector>
#include <iostream>
using namespace std;

int main() {
    vector<int> v = {1, 2, 2, 2, 3, 4, 5};
    int target = 2;

    auto lower = lower_bound(v.begin(), v.end(), target);
    auto upper = upper_bound(v.begin(), v.end(), target);

    cout << target << "出现在位置：";
    for (auto it = lower; it != upper; it++) {
        cout << (it - v.begin()) << " ";
    }
    cout << endl;

    cout << target << "出现了" << (upper - lower) << "次" << endl;

    return 0;
}
```

### 示例3：生成指定排列

```cpp
#include <algorithm>
#include <string>
#include <iostream>
using namespace std;

// 生成1到n的第k个排列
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

int main() {
    cout << "1到3的第3个排列: " << getPermutation(3, 3) << endl;
    cout << "1到4的第10个排列: " << getPermutation(4, 10) << endl;

    return 0;
}
```

### 示例4：数组旋转

```cpp
#include <algorithm>
#include <vector>
#include <iostream>
using namespace std;

// 将数组右移k位
void rotateRight(vector<int>& v, int k) {
    int n = v.size();
    k = k % n;
    // 右移k位 = 左移(n-k)位
    rotate(v.begin(), v.begin() + (n - k), v.end());
}

int main() {
    vector<int> v = {1, 2, 3, 4, 5, 6, 7};

    rotateRight(v, 3);

    for (int x : v) {
        cout << x << " ";
    }
    // 输出: 5 6 7 1 2 3 4

    return 0;
}
```

### 示例5：区间合并

```cpp
#include <algorithm>
#include <vector>
#include <iostream>
using namespace std;

vector<pair<int, int>> merge(vector<pair<int, int>>& intervals) {
    if (intervals.empty()) return {};

    // 按起点排序
    sort(intervals.begin(), intervals.end());

    vector<pair<int, int>> result;
    result.push_back(intervals[0]);

    for (int i = 1; i < intervals.size(); i++) {
        if (intervals[i].first <= result.back().second) {
            // 有重叠，合并
            result.back().second = max(result.back().second, intervals[i].second);
        } else {
            // 无重叠，加入新区间
            result.push_back(intervals[i]);
        }
    }

    return result;
}

int main() {
    vector<pair<int, int>> intervals = {{1,3}, {2,6}, {8,10}, {15,18}};

    auto merged = merge(intervals);

    for (auto [start, end] : merged) {
        cout << "[" << start << "," << end << "] ";
    }
    // 输出: [1,6] [8,10] [15,18]

    return 0;
}
```

## 课后作业

### 必做题

1. **P1093：奖学金**
   - 题目链接：https://www.luogu.com.cn/problem/P1093
   - 难度：普及-
   - 知识点：结构体排序、多关键字排序

2. **P1923：求第k小的数**
   - 题目链接：https://www.luogu.com.cn/problem/P1923
   - 难度：普及/提高-
   - 知识点：快速选择、nth_element

3. **P2249：查找**
   - 题目链接：https://www.luogu.com.cn/problem/P2249
   - 难度：普及-
   - 知识点：二分查找、lower_bound

### 选做题

1. **LeetCode 31：下一个排列**
   - 题目链接：https://leetcode.cn/problems/next-permutation/
   - 难度：中等
   - 知识点：next_permutation

2. **LeetCode 46：全排列**
   - 题目链接：https://leetcode.cn/problems/permutations/
   - 难度：中等
   - 知识点：next_permutation、回溯

3. **LeetCode 189：旋转数组**
   - 题目链接：https://leetcode.cn/problems/rotate-array/
   - 难度：中等
   - 知识点：reverse、rotate

4. **LeetCode 242：有效的字母异位词**
   - 题目链接：https://leetcode.cn/problems/valid-anagram/
   - 难度：简单
   - 知识点：sort、字符统计

## 重点记忆

### STL算法函数速查表

| 函数 | 时间复杂度 | 是否需要有序 | 主要用途 |
|------|-----------|-------------|---------|
| sort | O(n log n) | 否 | 排序 |
| stable_sort | O(n log n) | 否 | 稳定排序 |
| binary_search | O(log n) | 是 | 判断元素是否存在 |
| lower_bound | O(log n) | 是 | 第一个>=x的位置 |
| upper_bound | O(log n) | 是 | 第一个>x的位置 |
| next_permutation | O(n) | 否 | 下一个排列 |
| reverse | O(n) | 否 | 反转 |
| rotate | O(n) | 否 | 旋转 |
| unique | O(n) | 是（相邻去重） | 去除相邻重复 |
| find | O(n) | 否 | 查找元素 |
| count | O(n) | 否 | 统计元素 |
| accumulate | O(n) | 否 | 求和/累积 |
| min_element | O(n) | 否 | 最小元素 |
| max_element | O(n) | 否 | 最大元素 |

### lambda表达式捕获方式

| 捕获方式 | 说明 | 示例 |
|---------|------|------|
| [] | 不捕获任何变量 | `[](int x) { return x * 2; }` |
| [x] | 值捕获变量x | `[x](int y) { return x + y; }` |
| [&x] | 引用捕获变量x | `[&x]() { x++; }` |
| [=] | 值捕获所有变量 | `[=](int y) { return x + y; }` |
| [&] | 引用捕获所有变量 | `[&]() { x++; y++; }` |
| [=, &x] | 值捕获所有，x引用捕获 | `[=, &x]() { x++; }` |

### 关键要点

1. **二分查找三件套**：binary_search（判断）、lower_bound（>=）、upper_bound（>）
2. **unique配合erase**：去重后必须用erase删除多余元素
3. **accumulate初始值**：初始值类型决定返回值类型
4. **lambda捕获**：不修改用值捕获，需要修改用引用捕获
5. **排序稳定性**：需要保持相等元素顺序时用stable_sort

### 效率提升技巧

1. 优先使用STL算法而不是手写循环
2. 利用lambda表达式简化代码
3. 合理使用二分查找提升效率
4. 注意算法的时间复杂度
5. 理解算法的前置条件（如是否需要有序）
