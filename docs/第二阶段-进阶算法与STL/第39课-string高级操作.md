# 第38课：string高级操作

## 课程信息
- 课时：1课时
- 难度：基础
- 类型：STL字符串
- 目标：掌握string的高级用法

## 教学目标
1. 掌握substr子串操作
2. 掌握find查找函数
3. 掌握replace替换函数
4. 理解stringstream流操作
5. 掌握字符串分割技巧
6. 了解字符串与数字转换

## 知识点清单
- substr、find、rfind
- replace、insert、erase
- stringstream
- to_string、stoi
- 字符串分割
- 字符串匹配

---

## 一、子串操作

### 1.1 substr

```cpp
string s = "Hello World";

// substr(pos, len)：从pos开始，长度为len
string sub1 = s.substr(0, 5);  // "Hello"
string sub2 = s.substr(6);     // "World"（省略len，到末尾）
string sub3 = s.substr(6, 3);  // "Wor"

cout << sub1 << endl;
```

---

## 二、查找操作

### 2.1 find

```cpp
string s = "Hello World";

// 查找子串
size_t pos1 = s.find("World");
if (pos1 != string::npos) {
    cout << "找到，位置: " << pos1 << endl;  // 6
}

// 查找字符
size_t pos2 = s.find('o');
cout << pos2 << endl;  // 4（第一个'o'）

// 从指定位置开始查找
size_t pos3 = s.find('o', 5);  // 从索引5开始
cout << pos3 << endl;  // 7
```

### 2.2 rfind反向查找

```cpp
string s = "Hello World";

// 从后向前查找
size_t pos = s.rfind('o');
cout << pos << endl;  // 7（最后一个'o'）
```

### 2.3 find_first_of/find_last_of

```cpp
string s = "Hello World";

// 查找第一个出现的任意字符
size_t pos1 = s.find_first_of("aeiou");
cout << pos1 << endl;  // 1（'e'）

// 查找最后一个出现的任意字符
size_t pos2 = s.find_last_of("aeiou");
cout << pos2 << endl;  // 7（'o'）
```

---

## 三、修改操作

### 3.1 replace替换

```cpp
string s = "Hello World";

// replace(pos, len, str)
s.replace(6, 5, "C++");
cout << s << endl;  // "Hello C++"

// 替换所有出现的子串
string text = "aba aba aba";
size_t pos = 0;
while ((pos = text.find("aba", pos)) != string::npos) {
    text.replace(pos, 3, "xxx");
    pos += 3;
}
cout << text << endl;  // "xxx xxx xxx"
```

### 3.2 insert插入

```cpp
string s = "Hello World";

// insert(pos, str)
s.insert(5, " Beautiful");
cout << s << endl;  // "Hello Beautiful World"
```

### 3.3 erase删除

```cpp
string s = "Hello World";

// erase(pos, len)
s.erase(5, 6);
cout << s << endl;  // "Hello"

// 删除所有空格
s.erase(remove(s.begin(), s.end(), ' '), s.end());
```

---

## 四、stringstream流操作

### 4.1 字符串分割

```cpp
#include <sstream>

string s = "apple banana orange";
stringstream ss(s);
string word;

while (ss >> word) {
    cout << word << endl;
}
// 输出：
// apple
// banana
// orange
```

### 4.2 字符串拼接

```cpp
stringstream ss;
ss << "Hello" << " " << "World" << " " << 2024;

string result = ss.str();
cout << result << endl;  // "Hello World 2024"
```

### 4.3 字符串解析

```cpp
string s = "1,2,3,4,5";
stringstream ss(s);
int num;
char comma;

while (ss >> num) {
    cout << num << " ";
    ss >> comma;  // 读取逗号
}
```

---

## 五、类型转换

### 5.1 数字转字符串

```cpp
// to_string（C++11）
int num = 123;
string s1 = to_string(num);
cout << s1 << endl;  // "123"

double d = 3.14;
string s2 = to_string(d);
cout << s2 << endl;  // "3.140000"
```

### 5.2 字符串转数字

```cpp
// stoi、stol、stof、stod
string s1 = "123";
int num = stoi(s1);
cout << num << endl;  // 123

string s2 = "3.14";
double d = stod(s2);
cout << d << endl;  // 3.14

// atoi（C风格）
const char* str = "456";
int n = atoi(str);
cout << n << endl;  // 456
```

---

## 六、字符串分割

### 6.1 按空格分割

```cpp
vector<string> split(const string& s) {
    vector<string> result;
    stringstream ss(s);
    string word;

    while (ss >> word) {
        result.push_back(word);
    }

    return result;
}

// 使用
string s = "apple banana orange";
auto words = split(s);
for (const auto& word : words) {
    cout << word << endl;
}
```

### 6.2 按分隔符分割

```cpp
vector<string> split(const string& s, char delim) {
    vector<string> result;
    stringstream ss(s);
    string item;

    while (getline(ss, item, delim)) {
        result.push_back(item);
    }

    return result;
}

// 使用
string s = "1,2,3,4,5";
auto nums = split(s, ',');
for (const auto& num : nums) {
    cout << num << endl;
}
```

---

## 七、实战应用

### 7.1 例题：反转字符串中的单词

```cpp
// LeetCode 151
string reverseWords(string s) {
    stringstream ss(s);
    string word;
    vector<string> words;

    while (ss >> word) {
        words.push_back(word);
    }

    reverse(words.begin(), words.end());

    string result;
    for (int i = 0; i < words.size(); i++) {
        if (i > 0) result += " ";
        result += words[i];
    }

    return result;
}
```

### 7.2 例题：验证IP地址

```cpp
// LeetCode 468
bool isIPv4(const string& s) {
    stringstream ss(s);
    string part;
    int count = 0;

    while (getline(ss, part, '.')) {
        count++;
        if (part.empty() || part.length() > 3) return false;
        if (part.length() > 1 && part[0] == '0') return false;

        for (char c : part) {
            if (!isdigit(c)) return false;
        }

        int num = stoi(part);
        if (num < 0 || num > 255) return false;
    }

    return count == 4;
}
```

---

## 八、字符串算法

### 8.1 KMP模式匹配

```cpp
vector<int> getNext(const string& pattern) {
    int m = pattern.length();
    vector<int> next(m);
    next[0] = 0;

    for (int i = 1, j = 0; i < m; i++) {
        while (j > 0 && pattern[i] != pattern[j]) {
            j = next[j - 1];
        }
        if (pattern[i] == pattern[j]) {
            j++;
        }
        next[i] = j;
    }

    return next;
}

int strStr(const string& text, const string& pattern) {
    int n = text.length(), m = pattern.length();
    auto next = getNext(pattern);

    for (int i = 0, j = 0; i < n; i++) {
        while (j > 0 && text[i] != pattern[j]) {
            j = next[j - 1];
        }
        if (text[i] == pattern[j]) {
            j++;
        }
        if (j == m) {
            return i - m + 1;
        }
    }

    return -1;
}
```

---

## 九、课堂练习

### 练习1：字符串分割
实现split函数，支持多种分隔符。

### 练习2：字符串替换
实现replaceAll函数，替换所有匹配的子串。

### 练习3：单词统计
统计字符串中每个单词出现的次数。

---

## 十、作业

### 基础题
1. 反转字符串（LeetCode 344）
2. 字符串中的第一个唯一字符（LeetCode 387）
3. 有效的字母异位词（LeetCode 242）

### 进阶题
1. 反转字符串中的单词（LeetCode 151）
2. 最长公共前缀（LeetCode 14）
3. 实现strStr()（LeetCode 28）

### 挑战题
1. 验证IP地址（LeetCode 468）
2. 重复的子字符串（LeetCode 459）

---

**下节预告：** 第34课将学习pair与tuple。
