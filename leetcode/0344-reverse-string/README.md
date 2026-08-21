# [0344] Reverse String

- Problem Link: https://leetcode.com/problems/reverse-string/
- Difficulty: Easy
- Tags: two-pointers, string
- Date: 2026-08-09

## 1. Problem Summary

编写一个函数，将输入的字符数组 `s` **原地**反转，不分配额外空间（除 O(1) 额外变量外）。

示例：

```text
Input:  ["h","e","l","l","o"]        => Output: ["o","l","l","e","h"]
Input:  ["H","a","n","n","a","h"]    => Output: ["h","a","n","n","a","H"]
```

要求：`s` 是字符数组，返回值类型为 `void`，直接修改原数组。

## 2. Core Idea

### 双指针交换

1. 左指针 `i` 指向数组头部，右指针 `j` 指向数组尾部。
2. 交换 `s[i]` 和 `s[j]`，然后 `i` 右移、`j` 左移。
3. 当 `i >= j` 时停止。

```python
i, j = 0, len(s) - 1
while i < j:
    s[i], s[j] = s[j], s[i]
    i += 1
    j -= 1
```

### Edge cases

- 空数组 `[]`：直接返回，无需操作。
- 单元素数组 `["a"]`：`i == j`，循环不执行，原地不变，正确。
- 偶数长度：指针恰好在中间相遇后交错，循环终止，正确。
- 奇数长度：中间元素无需交换，左右指针越过中间后终止，正确。

## 3. Complexity

- Time: `O(n)`，其中 `n` 是数组长度，最多交换 `n//2` 次。
- Space: `O(1)`，仅使用两个指针变量。

## 4. What I Learned / Pitfalls

- Learned:
  - Python 支持多变量交换 `a, b = b, a`，不需要临时变量即可完成原地交换。
  - 双指针从两端向中间收敛是原地反转的标准模式。
- Pitfalls:
  - 不能返回新数组，题目要求原地修改并返回 `void`。
  - 循环条件必须是 `i < j`，不能用 `i <= j`（否则中间元素会被自己与自己交换，虽结果正确但多余）。
  - 偶数长度时，两个指针会在中间两个元素交换后交错，若条件写成 `i <= j` 会导致越界或多余操作。

## 5. Alternative Approach (Optional)

- **切片赋值**：`s[:] = s[::-1]` 代码更简洁，但创建了新列表，空间 `O(n)`，违反原地要求。
- **递归交换**：用递归函数从两端向中间递归交换，代码可读性好但引入调用栈 `O(n)` 空间，不推荐。