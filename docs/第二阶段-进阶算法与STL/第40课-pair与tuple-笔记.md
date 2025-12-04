# 第40课：pair与tuple - 学习笔记

## 核心概念

### 1. pair概述

**pair**是C++标准库提供的模板类，用于将两个值组合成一个单元：
- 定义在`<utility>`头文件中
- 包含两个公有成员：`first`和`second`
- 两个元素可以是不同类型
- 支持比较运算符（先比first，再比second）
- 常用于返回多个值、map的元素类型等

### 2. tuple概述

**tuple**是pair的泛化版本：
- 定义在`<tuple>`头文件中
- 可以存储任意数量的元素
- 元素类型可以不同
- 使用`get<N>()`访问第N个元素
- 支持tie解包和结构化绑定（C++17）

### 3. 数据结构选择

| 特性 | pair | tuple | struct |
|------|------|-------|--------|
| 元素数量 | 2个 | 任意个 | 任意个 |
| 访问方式 | .first, .second | get<N>() | .成员名 |
| 可读性 | 较好 | 较差 | 最好 |
| 定义复杂度 | 低 | 低 | 中 |
| 适用场景 | 临时组合两个值 | 临时组合多个值 | 复杂业务逻辑 |

## 关键代码示例

### 1. pair基本操作

```cpp
#include <utility>
#include <string>
#include <iostream>
using namespace std;

int main() {
    // 声明和初始化
    pair<int, string> p1;
    pair<int, string> p2(1, "apple");
    pair<int, string> p3 = {2, "banana"};
    auto p4 = make_pair(3, "orange");

    // 访问元素
    cout << p2.first << ", " << p2.second << endl;  // 1, apple

    // 修改元素
    p2.first = 10;
    p2.second = "pear";

    return 0;
}
```

### 2. pair比较与排序

```cpp
#include <algorithm>
#include <vector>
#include <utility>
#include <iostream>
using namespace std;

int main() {
    vector<pair<int, int>> vec = {
        {3, 1},
        {1, 2},
        {2, 3},
        {1, 1}
    };

    // 默认排序：先按first升序，再按second升序
    sort(vec.begin(), vec.end());
    // 结果: {(1,1), (1,2), (2,3), (3,1)}

    // 自定义排序：first升序，second降序
    sort(vec.begin(), vec.end(), [](const auto& a, const auto& b) {
        if (a.first != b.first) return a.first < b.first;
        return a.second > b.second;
    });

    for (const auto& [x, y] : vec) {
        cout << "(" << x << "," << y << ") ";
    }

    return 0;
}
```

### 3. pair常见应用

```cpp
#include <utility>
#include <map>
#include <queue>
#include <iostream>
using namespace std;

// 应用1：返回多个值
pair<int, int> divmod(int a, int b) {
    return {a / b, a % b};
}

int main() {
    // 使用结构化绑定接收
    auto [quotient, remainder] = divmod(17, 5);
    cout << "商: " << quotient << ", 余数: " << remainder << endl;

    // 应用2：map遍历
    map<string, int> m = {{"apple", 3}, {"banana", 2}};
    for (const auto& [key, value] : m) {
        cout << key << ": " << value << endl;
    }

    // 应用3：优先队列
    priority_queue<pair<int, int>> pq;
    pq.push({3, 1});
    pq.push({1, 2});
    pq.push({2, 3});

    while (!pq.empty()) {
        auto [first, second] = pq.top();
        pq.pop();
        cout << first << ", " << second << endl;
    }

    return 0;
}
```

### 4. tuple基本操作

```cpp
#include <tuple>
#include <string>
#include <iostream>
using namespace std;

int main() {
    // 声明和初始化
    tuple<int, string, double> t1;
    tuple<int, string, double> t2(1, "apple", 3.14);
    auto t3 = make_tuple(2, "banana", 2.71);

    // 访问元素
    cout << get<0>(t2) << endl;  // 1
    cout << get<1>(t2) << endl;  // "apple"
    cout << get<2>(t2) << endl;  // 3.14

    // 修改元素
    get<0>(t2) = 10;

    return 0;
}
```

### 5. tuple解包

```cpp
#include <tuple>
#include <string>
#include <iostream>
using namespace std;

int main() {
    tuple<int, string, double> t(1, "apple", 3.14);

    // 方法1：tie解包
    int num;
    string str;
    double val;
    tie(num, str, val) = t;

    // 忽略某些元素
    tie(num, ignore, val) = t;

    // 方法2：结构化绑定（C++17）
    auto [n, s, v] = t;
    cout << n << ", " << s << ", " << v << endl;

    return 0;
}
```

### 6. tuple在排序中的应用

```cpp
#include <algorithm>
#include <vector>
#include <tuple>
#include <string>
using namespace std;

struct Student {
    string name;
    int score;
    int age;
};

int main() {
    vector<Student> students = {
        {"Alice", 90, 20},
        {"Bob", 85, 19},
        {"Charlie", 90, 19}
    };

    // 使用tuple实现多关键字排序
    // 分数降序、年龄升序、姓名升序
    sort(students.begin(), students.end(), [](const Student& a, const Student& b) {
        return make_tuple(-a.score, a.age, a.name) <
               make_tuple(-b.score, b.age, b.name);
    });

    return 0;
}
```

## 常见错误

### 错误1：混淆pair的first和second

```cpp
// 错误示例
pair<string, int> p("apple", 3);
cout << p.second << endl;  // 意图输出名字，但输出了数字

// 正确做法：注意pair的类型顺序
pair<string, int> p("apple", 3);
cout << p.first << endl;  // 输出"apple"
```

### 错误2：tuple使用非常量索引

```cpp
// 错误示例
tuple<int, string, double> t(1, "apple", 3.14);
int i = 1;
cout << get<i>(t) << endl;  // 编译错误：i必须是编译期常量

// 正确做法：使用常量或字面量
cout << get<1>(t) << endl;
```

### 错误3：忘记make_tuple的类型推导

```cpp
// 错误示例
auto t = make_tuple(1, 2.5, "hello");
// "hello"是const char*，不是string

// 正确做法：显式指定类型
auto t = make_tuple<int, double, string>(1, 2.5, "hello");
```

### 错误4：结构化绑定使用旧版本编译器

```cpp
// 错误示例（需要C++17）
auto [x, y] = make_pair(1, 2);  // C++17以下版本编译失败

// 正确做法：使用tie
int x, y;
tie(x, y) = make_pair(1, 2);
```

## 示例程序

### 示例1：坐标点排序

```cpp
#include <algorithm>
#include <vector>
#include <utility>
#include <cmath>
#include <iostream>
using namespace std;

int main() {
    vector<pair<int, int>> points = {{3,4}, {1,2}, {3,1}, {1,5}};

    // 按x坐标升序
    sort(points.begin(), points.end());

    // 按到原点的距离升序
    sort(points.begin(), points.end(), [](const auto& a, const auto& b) {
        double dist_a = sqrt(a.first * a.first + a.second * a.second);
        double dist_b = sqrt(b.first * b.first + b.second * b.second);
        return dist_a < dist_b;
    });

    // 按x+y降序
    sort(points.begin(), points.end(), [](const auto& a, const auto& b) {
        return a.first + a.second > b.first + b.second;
    });

    for (const auto& [x, y] : points) {
        cout << "(" << x << "," << y << ") ";
    }

    return 0;
}
```

### 示例2：区间合并

```cpp
#include <algorithm>
#include <vector>
#include <utility>
#include <iostream>
using namespace std;

vector<pair<int, int>> merge(vector<pair<int, int>>& intervals) {
    if (intervals.empty()) return {};

    sort(intervals.begin(), intervals.end());

    vector<pair<int, int>> result;
    result.push_back(intervals[0]);

    for (int i = 1; i < intervals.size(); i++) {
        if (intervals[i].first <= result.back().second) {
            result.back().second = max(result.back().second, intervals[i].second);
        } else {
            result.push_back(intervals[i]);
        }
    }

    return result;
}

int main() {
    vector<pair<int, int>> intervals = {{1,3}, {2,6}, {8,10}, {15,18}};
    auto merged = merge(intervals);

    for (const auto& [start, end] : merged) {
        cout << "[" << start << "," << end << "] ";
    }
    // 输出: [1,6] [8,10] [15,18]

    return 0;
}
```

### 示例3：统计函数返回多值

```cpp
#include <tuple>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;

tuple<int, int, double> getStatistics(const vector<int>& v) {
    int minVal = *min_element(v.begin(), v.end());
    int maxVal = *max_element(v.begin(), v.end());
    double avgVal = accumulate(v.begin(), v.end(), 0.0) / v.size();

    return make_tuple(minVal, maxVal, avgVal);
}

int main() {
    vector<int> v = {3, 1, 4, 1, 5, 9, 2, 6};

    auto [minVal, maxVal, avgVal] = getStatistics(v);

    cout << "最小值: " << minVal << endl;
    cout << "最大值: " << maxVal << endl;
    cout << "平均值: " << avgVal << endl;

    return 0;
}
```

### 示例4：书籍信息管理

```cpp
#include <algorithm>
#include <vector>
#include <tuple>
#include <string>
#include <iostream>
using namespace std;

struct Book {
    string title;
    string author;
    double price;
    int pages;
};

int main() {
    vector<Book> books = {
        {"C++ Primer", "Lippman", 99.9, 800},
        {"Effective C++", "Meyers", 79.9, 300},
        {"C++ Primer", "Lippman", 99.9, 900}
    };

    // 按价格降序、页数升序排序
    sort(books.begin(), books.end(), [](const Book& a, const Book& b) {
        return make_tuple(-a.price, a.pages) < make_tuple(-b.price, b.pages);
    });

    for (const auto& book : books) {
        cout << book.title << ", " << book.price << ", " << book.pages << endl;
    }

    return 0;
}
```

### 示例5：最接近原点的K个点

```cpp
#include <queue>
#include <vector>
#include <utility>
#include <cmath>
#include <iostream>
using namespace std;

vector<pair<int, int>> kClosest(vector<pair<int, int>>& points, int k) {
    auto cmp = [](const pair<double, pair<int, int>>& a,
                  const pair<double, pair<int, int>>& b) {
        return a.first < b.first;  // 大顶堆
    };

    priority_queue<pair<double, pair<int, int>>,
                   vector<pair<double, pair<int, int>>>,
                   decltype(cmp)> pq(cmp);

    for (const auto& [x, y] : points) {
        double dist = sqrt(x * x + y * y);
        pq.push({dist, {x, y}});

        if (pq.size() > k) {
            pq.pop();
        }
    }

    vector<pair<int, int>> result;
    while (!pq.empty()) {
        result.push_back(pq.top().second);
        pq.pop();
    }

    return result;
}

int main() {
    vector<pair<int, int>> points = {{3,3}, {5,-1}, {-2,4}};
    int k = 2;

    auto closest = kClosest(points, k);

    for (const auto& [x, y] : closest) {
        cout << "(" << x << "," << y << ") ";
    }

    return 0;
}
```

## 课后作业

### 必做题

1. **P1093：奖学金**
   - 题目链接：https://www.luogu.com.cn/problem/P1093
   - 难度：普及-
   - 知识点：结构体、pair排序、多关键字排序

2. **P1428：小鱼比可爱**
   - 题目链接：https://www.luogu.com.cn/problem/P1428
   - 难度：普及-
   - 知识点：pair的应用、排序

### 选做题

1. **LeetCode 56：合并区间**
   - 题目链接：https://leetcode.cn/problems/merge-intervals/
   - 难度：中等
   - 知识点：pair排序、区间合并

2. **LeetCode 435：无重叠区间**
   - 题目链接：https://leetcode.cn/problems/non-overlapping-intervals/
   - 难度：中等
   - 知识点：pair排序、贪心算法

3. **LeetCode 973：最接近原点的K个点**
   - 题目链接：https://leetcode.cn/problems/k-closest-points-to-origin/
   - 难度：中等
   - 知识点：pair、优先队列、堆

4. **LeetCode 1030：距离顺序排列矩阵单元格**
   - 题目链接：https://leetcode.cn/problems/matrix-cells-in-distance-order/
   - 难度：简单
   - 知识点：pair排序、距离计算

## 重点记忆

### pair常用操作

| 操作 | 语法 | 说明 |
|------|------|------|
| 声明 | `pair<T1, T2> p;` | 声明pair |
| 初始化 | `pair<T1, T2> p(v1, v2);` | 构造函数 |
| 列表初始化 | `pair<T1, T2> p = {v1, v2};` | C++11 |
| make_pair | `auto p = make_pair(v1, v2);` | 自动类型推导 |
| 访问first | `p.first` | 第一个元素 |
| 访问second | `p.second` | 第二个元素 |
| 比较 | `p1 < p2` | 先比first再比second |

### tuple常用操作

| 操作 | 语法 | 说明 |
|------|------|------|
| 声明 | `tuple<T1, T2, T3> t;` | 声明tuple |
| 初始化 | `tuple<T1, T2, T3> t(v1, v2, v3);` | 构造函数 |
| make_tuple | `auto t = make_tuple(v1, v2, v3);` | 自动类型推导 |
| 访问元素 | `get<N>(t)` | 访问第N个元素（从0开始） |
| tie解包 | `tie(a, b, c) = t;` | 解包到变量 |
| 忽略元素 | `tie(a, ignore, c) = t;` | 忽略某些元素 |
| 结构化绑定 | `auto [a, b, c] = t;` | C++17 |

### pair比较规则

```cpp
pair<int, int> p1(1, 2);
pair<int, int> p2(1, 3);
pair<int, int> p3(2, 1);

// 比较规则：
// 1. 先比较first
// 2. first相等时，再比较second
p1 < p2  // true  (first相等，second: 2 < 3)
p1 < p3  // true  (first不等，1 < 2)
```

### 数据结构选择指南

**使用pair的场景：**
- 需要临时组合两个值
- map的键值对
- 需要按两个关键字排序
- 函数需要返回两个值

**使用tuple的场景：**
- 需要临时组合3-5个值
- 实现多关键字排序（使用make_tuple）
- 函数需要返回多个值

**使用struct的场景：**
- 数据结构复杂，需要清晰的成员名
- 需要添加成员函数
- 需要在多处复用
- 代码可读性要求高

### 关键要点

1. **pair排序**：默认先按first排序，再按second排序
2. **tuple访问**：get<N>()的索引必须是编译期常量
3. **结构化绑定**：C++17新特性，让代码更简洁
4. **make_pair/make_tuple**：自动类型推导，避免写冗长的类型
5. **多关键字排序**：使用tuple可以简化代码

### 性能考虑

1. pair和tuple都是值语义，赋值时会复制
2. 作为函数参数时建议使用const引用
3. 小对象（如两个int）可以直接传值
4. 大对象建议使用引用或移动语义

### 实用技巧

```cpp
// 技巧1：交换pair的两个元素
pair<int, int> p(1, 2);
swap(p.first, p.second);  // p变为(2, 1)

// 技巧2：使用pair作为map的value返回
map<string, int> m;
auto result = m.insert({"key", 100});
if (result.second) {
    cout << "插入成功" << endl;
}

// 技巧3：使用tuple简化多关键字排序
sort(v.begin(), v.end(), [](const auto& a, const auto& b) {
    return make_tuple(a.x, -a.y, a.z) < make_tuple(b.x, -b.y, b.z);
});

// 技巧4：使用结构化绑定遍历map
for (const auto& [key, value] : myMap) {
    cout << key << ": " << value << endl;
}
```

### C++17特性

结构化绑定（Structured Binding）是C++17的重要特性：
```cpp
// pair
auto [x, y] = make_pair(1, 2);

// tuple
auto [a, b, c] = make_tuple(1, 2.5, "hello");

// map遍历
for (const auto& [key, value] : myMap) { }

// 数组
int arr[] = {1, 2, 3};
auto [x, y, z] = arr;
```

如果编译器不支持C++17，使用tie代替：
```cpp
int x, y;
tie(x, y) = make_pair(1, 2);
```
