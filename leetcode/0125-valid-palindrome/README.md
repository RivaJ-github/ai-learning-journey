# [0125] Valid Palindrome

- Problem Link: https://leetcode.com/problems/valid-palindrome/
- Difficulty: Easy
- Tags: two-pointers, string
- Date: 2026-08-04

## 1. Problem Summary

给定一个字符串 `s`，判断它是否是**回文串**。

只考虑**字母和数字**字符，忽略大小写和其他所有字符（空格、标点等）。

示例：

```text
s = "A man, a plan, a canal: Panama"   => True  # 处理后为 "amanaplanacanalpanama"
s = "race a car"                        => False # 处理后为 "raceacar"
s = " "                                 => True  # 空串视作回文
```

## 2. Core Idea

### 方法一：预处理 + 双指针

1. 先将字符串过滤为仅含字母数字的 lowercase 字符串。
2. 用左右两个指针从两端向中间扫描，逐字符比较。
3. 若遇到不同字符则返回 `False`；指针相遇或交错则返回 `True`。

```python
filtered = ''.join(ch for ch in s if ch.isalnum()).lower()
i, j = 0, len(filtered) - 1
while i < j:
    if filtered[i] != filtered[j]:
        return False
    i += 1
    j -= 1
return True
```

### Edge cases

- 空字符串或纯非字母数字字符：返回 `True`（视为回文）。
- 单个字符：返回 `True`。
- 含空格、标点、大小写混合：应被正确忽略或统一处理。
- 非 ASCII 字符（如中文）：`str.isalnum()` 会返回 `True`，会被纳入比较。

## 3. Complexity

- Time: `O(n)`，其中 `n` 是原字符串长度。一次过滤 + 一次双指针扫描。
- Space: `O(n)`，存储过滤后的字符串（可优化至 `O(1)`，见下方替代方案）。

## 4. What I Learned / Pitfalls

- Learned:
  - 双指针是回文类问题的标准解法，避免额外空间的方法是在原字符串上直接跳过头尾无效字符。
  - Python 的 `str.isalnum()` 可以同时判断字母和数字，比手动检查 ASCII 范围更简洁。
- Pitfalls:
  - 忘记统一大小写会导致误判（如 `"A"` 和 `"a"` 被视为不同）。
  - 忘记过滤非字母数字字符（标点、空格）会破坏回文判断。
  - 对含中文字符的输入，`isalnum()` 同样返回 `True`，需根据题目具体要求决定是否纳入。

## 5. Alternative Approach (Optional)

- **原地双指针（O(1) 额外空间）**：不预先过滤字符串，而是用左右指针分别向中间移动，遇到非字母数字字符直接跳过。比较时统一转小写。空间降至 `O(1)`，但代码稍长。
- **反转比较**：过滤并转小写后，直接判断 `filtered == filtered[::-1]`。代码最短，但额外创建了反转字符串，空间仍为 `O(n)`。