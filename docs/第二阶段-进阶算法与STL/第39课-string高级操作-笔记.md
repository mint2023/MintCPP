# 第39课：string高级操作 - 学习笔记

## 核心概念

### 1. string基础回顾

string是C++标准库提供的字符串类，相比C风格字符串（char数组）具有以下优势：
- 自动管理内存
- 支持动态扩展
- 提供丰富的成员函数
- 支持运算符重载（+、==、<等）
- 更安全、更易用

### 2. string操作分类

| 分类 | 主要函数 | 功能 |
|------|---------|------|
| 子串操作 | substr | 提取子串 |
| 查找操作 | find、rfind、find_first_of、find_last_of | 查找子串或字符 |
| 修改操作 | replace、insert、erase | 替换、插入、删除 |
| 流操作 | stringstream | 分割、拼接、解析 |
| 类型转换 | to_string、stoi、stol、stof、stod | 字符串与数字互转 |

## 关键代码示例

### 1. 子串操作

```cpp
#include <string>
#include <iostream>
using namespace std;

int main() {
    string s = "Hello World";

    // substr(pos, len)：从pos开始，长度为len
    string sub1 = s.substr(0, 5);  // "Hello"
    string sub2 = s.substr(6);     // "World"（省略len，到末尾）
    string sub3 = s.substr(6, 3);  // "Wor"

    cout << sub1 << endl;
    cout << sub2 << endl;
    cout << sub3 << endl;

    return 0;
}
```

### 2. 查找操作

```cpp
#include <string>
#include <iostream>
using namespace std;

int main() {
    string s = "Hello World";

    // find：正向查找
    size_t pos1 = s.find("World");  // 6
    size_t pos2 = s.find('o');      // 4（第一个'o'）
    size_t pos3 = s.find('o', 5);   // 7（从索引5开始找）

    // rfind：反向查找
    size_t pos4 = s.rfind('o');     // 7（最后一个'o'）

    // find_first_of：查找第一个出现的任意字符
    size_t pos5 = s.find_first_of("aeiou");  // 1（'e'）

    // find_last_of：查找最后一个出现的任意字符
    size_t pos6 = s.find_last_of("aeiou");   // 7（'o'）

    // 判断是否找到
    if (pos1 != string::npos) {
        cout << "找到了" << endl;
    }

    return 0;
}
```

### 3. 修改操作

```cpp
#include <string>
#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    // replace：替换
    string s1 = "Hello World";
    s1.replace(6, 5, "C++");
    cout << s1 << endl;  // "Hello C++"

    // 替换所有出现的子串
    string s2 = "aba aba aba";
    size_t pos = 0;
    while ((pos = s2.find("aba", pos)) != string::npos) {
        s2.replace(pos, 3, "xxx");
        pos += 3;
    }
    cout << s2 << endl;  // "xxx xxx xxx"

    // insert：插入
    string s3 = "Hello World";
    s3.insert(5, " Beautiful");
    cout << s3 << endl;  // "Hello Beautiful World"

    // erase：删除
    string s4 = "Hello World";
    s4.erase(5, 6);
    cout << s4 << endl;  // "Hello"

    // 删除所有空格
    string s5 = "Hello World";
    s5.erase(remove(s5.begin(), s5.end(), ' '), s5.end());
    cout << s5 << endl;  // "HelloWorld"

    return 0;
}
```

### 4. stringstream流操作

```cpp
#include <sstream>
#include <string>
#include <vector>
#include <iostream>
using namespace std;

int main() {
    // 字符串分割（按空格）
    string s1 = "apple banana orange";
    stringstream ss1(s1);
    string word;

    while (ss1 >> word) {
        cout << word << endl;
    }

    // 字符串拼接
    stringstream ss2;
    ss2 << "Hello" << " " << "World" << " " << 2024;
    string result = ss2.str();
    cout << result << endl;  // "Hello World 2024"

    // 字符串解析
    string s2 = "1,2,3,4,5";
    stringstream ss3(s2);
    int num;
    char comma;

    while (ss3 >> num) {
        cout << num << " ";
        ss3 >> comma;  // 读取逗号
    }

    return 0;
}
```

### 5. 类型转换

```cpp
#include <string>
#include <iostream>
using namespace std;

int main() {
    // 数字转字符串
    int num = 123;
    string s1 = to_string(num);
    cout << s1 << endl;  // "123"

    double d = 3.14;
    string s2 = to_string(d);
    cout << s2 << endl;  // "3.140000"

    // 字符串转数字
    string s3 = "123";
    int num2 = stoi(s3);
    cout << num2 << endl;  // 123

    string s4 = "3.14";
    double d2 = stod(s4);
    cout << d2 << endl;  // 3.14

    // C风格转换
    const char* str = "456";
    int n = atoi(str);
    cout << n << endl;  // 456

    return 0;
}
```

### 6. 字符串分割函数

```cpp
#include <sstream>
#include <string>
#include <vector>
using namespace std;

// 按空格分割
vector<string> split(const string& s) {
    vector<string> result;
    stringstream ss(s);
    string word;

    while (ss >> word) {
        result.push_back(word);
    }

    return result;
}

// 按指定分隔符分割
vector<string> split(const string& s, char delim) {
    vector<string> result;
    stringstream ss(s);
    string item;

    while (getline(ss, item, delim)) {
        result.push_back(item);
    }

    return result;
}

int main() {
    string s1 = "apple banana orange";
    auto words = split(s1);

    string s2 = "1,2,3,4,5";
    auto nums = split(s2, ',');

    return 0;
}
```

## 常见错误

### 错误1：find找不到时未检查npos

```cpp
// 错误示例
string s = "Hello World";
size_t pos = s.find("C++");
cout << s.substr(pos) << endl;  // pos是npos，未定义行为

// 正确做法
string s = "Hello World";
size_t pos = s.find("C++");
if (pos != string::npos) {
    cout << s.substr(pos) << endl;
}
```

### 错误2：substr参数越界

```cpp
// 错误示例
string s = "Hello";
string sub = s.substr(10);  // 起始位置超出范围

// 正确做法
string s = "Hello";
if (pos < s.length()) {
    string sub = s.substr(pos);
}
```

### 错误3：replace后位置错误

```cpp
// 错误示例
string s = "aba aba";
size_t pos = 0;
while ((pos = s.find("aba", pos)) != string::npos) {
    s.replace(pos, 3, "x");
    pos++;  // 错误：应该是pos += 1（新字符串长度）
}

// 正确做法
string s = "aba aba";
size_t pos = 0;
while ((pos = s.find("aba", pos)) != string::npos) {
    s.replace(pos, 3, "x");
    pos += 1;  // 移动到替换后的位置
}
```

### 错误4：stoi转换时未处理异常

```cpp
// 错误示例
string s = "abc";
int num = stoi(s);  // 抛出异常

// 正确做法
string s = "abc";
try {
    int num = stoi(s);
} catch (const invalid_argument& e) {
    cout << "转换失败" << endl;
}
```

## 示例程序

### 示例1：单词统计

```cpp
#include <sstream>
#include <string>
#include <map>
#include <iostream>
using namespace std;

int main() {
    string text = "apple banana apple orange banana apple";
    stringstream ss(text);
    string word;
    map<string, int> wordCount;

    while (ss >> word) {
        wordCount[word]++;
    }

    for (const auto& [w, cnt] : wordCount) {
        cout << w << ": " << cnt << endl;
    }

    return 0;
}
```

### 示例2：实现replaceAll函数

```cpp
#include <string>
#include <iostream>
using namespace std;

string replaceAll(string str, const string& from, const string& to) {
    size_t pos = 0;
    while ((pos = str.find(from, pos)) != string::npos) {
        str.replace(pos, from.length(), to);
        pos += to.length();
    }
    return str;
}

int main() {
    string s = "hello world";
    cout << replaceAll(s, "o", "0") << endl;  // "hell0 w0rld"

    return 0;
}
```

### 示例3：反转字符串中的单词

```cpp
#include <sstream>
#include <string>
#include <vector>
#include <algorithm>
#include <iostream>
using namespace std;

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

int main() {
    string s = "the sky is blue";
    cout << reverseWords(s) << endl;  // "blue is sky the"

    return 0;
}
```

### 示例4：验证IPv4地址

```cpp
#include <sstream>
#include <string>
#include <iostream>
using namespace std;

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

int main() {
    cout << isIPv4("192.168.1.1") << endl;    // 1 (true)
    cout << isIPv4("192.168.01.1") << endl;   // 0 (false)
    cout << isIPv4("192.168.1.256") << endl;  // 0 (false)

    return 0;
}
```

### 示例5：字符串压缩

```cpp
#include <string>
#include <iostream>
using namespace std;

// 将"aaabbbccc"压缩为"a3b3c3"
string compress(const string& s) {
    if (s.empty()) return "";

    string result;
    int count = 1;

    for (int i = 1; i < s.length(); i++) {
        if (s[i] == s[i-1]) {
            count++;
        } else {
            result += s[i-1];
            result += to_string(count);
            count = 1;
        }
    }

    result += s.back();
    result += to_string(count);

    return result.length() < s.length() ? result : s;
}

int main() {
    cout << compress("aaabbbccc") << endl;  // "a3b3c3"
    cout << compress("abc") << endl;        // "abc"

    return 0;
}
```

## 课后作业

### 必做题

1. **LeetCode 344：反转字符串**
   - 题目链接：https://leetcode.cn/problems/reverse-string/
   - 难度：简单
   - 知识点：双指针、字符串操作

2. **LeetCode 387：字符串中的第一个唯一字符**
   - 题目链接：https://leetcode.cn/problems/first-unique-character-in-a-string/
   - 难度：简单
   - 知识点：字符统计

3. **LeetCode 242：有效的字母异位词**
   - 题目链接：https://leetcode.cn/problems/valid-anagram/
   - 难度：简单
   - 知识点：字符统计、排序

### 选做题

1. **LeetCode 151：反转字符串中的单词**
   - 题目链接：https://leetcode.cn/problems/reverse-words-in-a-string/
   - 难度：中等
   - 知识点：stringstream、字符串分割

2. **LeetCode 14：最长公共前缀**
   - 题目链接：https://leetcode.cn/problems/longest-common-prefix/
   - 难度：简单
   - 知识点：字符串比较

3. **LeetCode 28：实现strStr()**
   - 题目链接：https://leetcode.cn/problems/implement-strstr/
   - 难度：简单
   - 知识点：字符串匹配、KMP

4. **LeetCode 468：验证IP地址**
   - 题目链接：https://leetcode.cn/problems/validate-ip-address/
   - 难度：中等
   - 知识点：字符串分割、验证

5. **LeetCode 459：重复的子字符串**
   - 题目链接：https://leetcode.cn/problems/repeated-substring-pattern/
   - 难度：简单
   - 知识点：字符串匹配

## 重点记忆

### string常用函数速查表

| 函数 | 功能 | 返回值 | 示例 |
|------|------|--------|------|
| substr(pos, len) | 提取子串 | string | s.substr(0, 5) |
| find(str) | 查找子串 | size_t | s.find("hello") |
| rfind(str) | 反向查找 | size_t | s.rfind("world") |
| find_first_of(chars) | 查找任意字符 | size_t | s.find_first_of("aeiou") |
| replace(pos, len, str) | 替换 | string& | s.replace(0, 5, "hi") |
| insert(pos, str) | 插入 | string& | s.insert(5, "x") |
| erase(pos, len) | 删除 | string& | s.erase(0, 5) |
| length() / size() | 长度 | size_t | s.length() |
| empty() | 是否为空 | bool | s.empty() |
| clear() | 清空 | void | s.clear() |
| push_back(c) | 添加字符 | void | s.push_back('x') |
| pop_back() | 删除最后字符 | void | s.pop_back() |

### stringstream常用操作

| 操作 | 功能 | 示例 |
|------|------|------|
| `ss >> word` | 按空格读取 | `while (ss >> word)` |
| `getline(ss, str, delim)` | 按分隔符读取 | `getline(ss, item, ',')` |
| `ss << value` | 写入数据 | `ss << "hello" << 123` |
| `ss.str()` | 获取字符串 | `string s = ss.str()` |
| `ss.str(s)` | 设置字符串 | `ss.str("new string")` |
| `ss.clear()` | 清除状态 | `ss.clear()` |

### 类型转换函数

| 函数 | 功能 | 示例 |
|------|------|------|
| to_string(num) | 数字→字符串 | to_string(123) → "123" |
| stoi(str) | 字符串→int | stoi("123") → 123 |
| stol(str) | 字符串→long | stol("123456789") |
| stof(str) | 字符串→float | stof("3.14") → 3.14f |
| stod(str) | 字符串→double | stod("3.14") → 3.14 |
| atoi(str) | C风格，字符串→int | atoi("123") → 123 |

### 关键要点

1. **find返回npos**：未找到时返回string::npos，使用前必须检查
2. **substr自动截断**：len参数超出范围会自动截断到字符串末尾
3. **erase配合remove**：删除所有指定字符时使用`s.erase(remove(...), s.end())`
4. **stringstream分割**：按空格用`>>`，按其他分隔符用`getline`
5. **类型转换异常**：stoi等函数可能抛出异常，需要异常处理

### KMP算法要点

KMP（Knuth-Morris-Pratt）算法是高效的字符串匹配算法：
- 时间复杂度：O(n + m)
- 核心：利用部分匹配表（next数组）避免重复比较
- 应用：在文本串中查找模式串
- 适用场景：长文本中多次查找同一模式

### 实用技巧

1. **字符串反转**：`reverse(s.begin(), s.end())`
2. **大小写转换**：使用`transform`配合`tolower`/`toupper`
3. **去除空格**：`s.erase(remove(s.begin(), s.end(), ' '), s.end())`
4. **判断子串**：`s.find(sub) != string::npos`
5. **分割字符串**：使用stringstream或自定义split函数
