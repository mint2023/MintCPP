# 第39课：pair与tuple

## 课程信息
- 课时：0.5课时
- 难度：基础
- 类型：STL工具类
- 目标：掌握pair和tuple的使用

## 教学目标
1. 掌握pair的基本用法
2. 理解pair在排序中的应用
3. 掌握tuple的基本操作
4. 了解结构化绑定（C++17）
5. 能够选择合适的数据结构

## 知识点清单
- pair声明与操作
- make_pair
- pair排序规则
- tuple基础
- tie解包
- 结构化绑定

---

## 一、pair基础

### 1.1 什么是pair

**pair**：存储两个值的容器
- first：第一个元素
- second：第二个元素
- 常用于返回两个值或作为map的元素类型

### 1.2 pair声明与初始化

```cpp
#include <utility>
using namespace std;

// 声明
pair<int, string> p1;

// 初始化
pair<int, string> p2(1, "apple");
pair<int, string> p3 = {2, "banana"};

// make_pair
auto p4 = make_pair(3, "orange");

// 访问元素
cout << p2.first << ", " << p2.second << endl;
```

---

## 二、pair操作

### 2.1 pair比较

```cpp
pair<int, int> p1(1, 2);
pair<int, int> p2(1, 3);
pair<int, int> p3(2, 1);

// 先比较first，再比较second
cout << (p1 < p2) << endl;  // true (first相同，比较second)
cout << (p1 < p3) << endl;  // true (first不同)
```

### 2.2 pair排序

```cpp
vector<pair<int, int>> vec = {
    {3, 1},
    {1, 2},
    {2, 3},
    {1, 1}
};

// 默认排序：先按first升序，再按second升序
sort(vec.begin(), vec.end());
// 结果: {(1,1), (1,2), (2,3), (3,1)}

// 自定义排序
sort(vec.begin(), vec.end(), [](auto& a, auto& b) {
    if (a.first != b.first) return a.first < b.first;
    return a.second > b.second;  // second降序
});
```

---

## 三、pair应用

### 3.1 返回多个值

```cpp
pair<int, int> divmod(int a, int b) {
    return {a / b, a % b};  // 返回商和余数
}

auto [quotient, remainder] = divmod(17, 5);
cout << quotient << ", " << remainder << endl;  // 3, 2
```

### 3.2 map遍历

```cpp
map<string, int> m = {{"apple", 3}, {"banana", 2}};

for (const auto& p : m) {
    cout << p.first << ": " << p.second << endl;
}

// C++17结构化绑定
for (const auto& [key, value] : m) {
    cout << key << ": " << value << endl;
}
```

### 3.3 优先队列

```cpp
// 按first降序排列的优先队列
priority_queue<pair<int, int>> pq;

pq.push({3, 1});
pq.push({1, 2});
pq.push({2, 3});

while (!pq.empty()) {
    auto [first, second] = pq.top();
    pq.pop();
    cout << first << ", " << second << endl;
}
```

---

## 四、tuple基础

### 4.1 什么是tuple

**tuple**：存储多个值的容器（pair的泛化）
- 可以存储任意数量的元素
- 元素类型可以不同

### 4.2 tuple声明与操作

```cpp
#include <tuple>

// 声明
tuple<int, string, double> t1;

// 初始化
tuple<int, string, double> t2(1, "apple", 3.14);
auto t3 = make_tuple(2, "banana", 2.71);

// 访问元素
cout << get<0>(t2) << endl;  // 1
cout << get<1>(t2) << endl;  // "apple"
cout << get<2>(t2) << endl;  // 3.14

// 修改元素
get<0>(t2) = 10;
```

---

## 五、tuple操作

### 5.1 tie解包

```cpp
tuple<int, string, double> t(1, "apple", 3.14);

// tie解包
int num;
string str;
double val;

tie(num, str, val) = t;
cout << num << ", " << str << ", " << val << endl;

// 忽略某些元素
tie(num, ignore, val) = t;
```

### 5.2 结构化绑定（C++17）

```cpp
tuple<int, string, double> t(1, "apple", 3.14);

// 结构化绑定
auto [num, str, val] = t;
cout << num << ", " << str << ", " << val << endl;
```

---

## 六、实战应用

### 6.1 例题：按多个关键字排序

```cpp
struct Student {
    string name;
    int score;
    int age;
};

vector<Student> students = {
    {"Alice", 90, 20},
    {"Bob", 85, 19},
    {"Charlie", 90, 19}
};

// 方法1：使用tuple
sort(students.begin(), students.end(), [](const Student& a, const Student& b) {
    return make_tuple(-a.score, a.age, a.name) <
           make_tuple(-b.score, b.age, b.name);
});
// 按分数降序，年龄升序，姓名升序
```

### 6.2 例题：三数之和

```cpp
// 使用pair记录索引和值
vector<vector<int>> threeSum(vector<int>& nums) {
    vector<vector<int>> result;
    sort(nums.begin(), nums.end());

    for (int i = 0; i < nums.size(); i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;

        int left = i + 1, right = nums.size() - 1;

        while (left < right) {
            int sum = nums[i] + nums[left] + nums[right];

            if (sum == 0) {
                result.push_back({nums[i], nums[left], nums[right]});

                while (left < right && nums[left] == nums[left + 1]) left++;
                while (left < right && nums[right] == nums[right - 1]) right--;

                left++;
                right--;
            } else if (sum < 0) {
                left++;
            } else {
                right--;
            }
        }
    }

    return result;
}
```

---

## 七、性能对比

| 类型 | 存储元素数 | 访问方式 | 适用场景 |
|------|-----------|---------|---------|
| pair | 2 | .first, .second | 两个值 |
| tuple | 任意 | get<N>() | 多个值 |
| struct | 任意 | .成员名 | 复杂数据 |

**选择建议：**
- 两个值：用pair
- 3-5个值：用tuple
- 复杂结构：定义struct

---

## 八、课堂练习

### 练习1：pair排序
对pair数组进行多种方式排序。

### 练习2：tuple应用
使用tuple存储学生信息并排序。

### 练习3：返回多值
编写函数返回多个值。

---

## 九、作业

### 基础题
1. 使用pair实现坐标排序
2. 使用tuple存储多维数据
3. map遍历练习

### 进阶题
1. 合并区间（LeetCode 56）
2. 重叠区间（LeetCode 435）

---

**下节预告：** 第35课将学习STL综合应用。
