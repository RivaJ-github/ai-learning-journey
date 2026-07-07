# [0049] Group Anagrams

- Problem Link: https://leetcode.com/problems/group-anagrams/
- Difficulty: Medium
- Tags: array, hash-table, string, sorting
- Date: 2026-07-07

## 1. Problem Summary

给定字符串数组 `strs`，将**字母异位词**（anagram）分到同一组。异位词指字母相同、顺序不同的字符串。

返回分组结果，每组内顺序不限，组间顺序也不限。

示例：

```text
strs = ["eat","tea","tan","ate","nat","bat"]
=> [["bat"],["nat","tan"],["ate","eat","tea"]]

strs = [""]     => [[""]]
strs = ["a"]    => [["a"]]
```

## 2. Core Idea

### 关键：为每组异位词构造相同的「签名」

两个字符串是异位词，当且仅当各字母出现次数相同。因此可以用一个**规范化的 key** 把异位词映射到同一桶里。

常见 key 的写法：

| 方法 | key 示例（`"eat"`） | 说明 |
|---|---|---|
| 排序字符串 | `"aet"` | 直观，`O(k log k)`，`k` 为串长 |
| 26 位计数编码 | `"aet"` 或 `(1,0,1,0,...,1)` | 本解法采用：按 `a→z` 顺序拼接「字母 × 次数」 |
| 质数乘积 | 数值 | 可行但易溢出，不常用 |

### 本解法：计数 → 规范字符串

1. 用长度 26 的数组统计每个小写字母出现次数。
2. 从左到右扫描计数，把 `count > 0` 的字母按 `字母 * 次数` 拼成 key（如 `"eat"` → `"aet"`）。
3. 用 `dict[key]` 收集原字符串；最后 `return list(dict.values())`。

```python
counts = [0] * 26
for char in s:
    counts[ord(char) - ord('a')] += 1

code = ""
for i, count in enumerate(counts):
    if count > 0:
        code += chr(i + ord('a')) * count
```

### Edge cases

- 空数组：返回 `[]`。
- 单个空串 `[""]`：key 为空串，一组 `[[""]]`。
- 单字符、重复单词：都进同一桶。
- 没有异位词关系：每个串单独一组。

## 3. Complexity

设 `n` 为字符串个数，平均长度为 `k`。

- Time: `O(n · k)`。每个串统计 `O(k)`，拼 key 最多 `O(26)` 即 `O(k)`。
- Space: `O(n · k)`。哈希表存所有字符串；若 key 用排序则为 `O(n · k log k)` 因排序。

## 4. What I Learned / Pitfalls

- Learned:
  - 分组题的核心是设计**稳定且可比较的 key**，让「等价类」落到同一个哈希桶。
  - 异位词不必真的排序原串；**字母频次**就足够区分。
  - `defaultdict(list)` 或 `dict.setdefault` 可以少写 `if key not in dict` 分支。
- Pitfalls:
  - 返回的是 `list(dict.values())`，**组内、组间顺序都不保证**；自测时应对每组排序再比较。
  - 变量名不要用 `str`、`dict` 遮蔽内置类型，可读性差也容易埋坑。
  - `getCode` 的返回类型应是 `str`，不是 `int`。
  - 这题默认小写字母；若字符集变化，计数数组长度或 key 编码方式要跟着改。

## 5. Alternative Approach (Optional)

- **排序作 key**：`key = tuple(sorted(s))` 或 `"".join(sorted(s))`。代码最短，但每个串多一个 `O(k log k)` 排序。
- **计数元组作 key**：`key = tuple(counts)`，避免拼字符串，语义更直接。
- **`collections.defaultdict`**：`groups = defaultdict(list)`，循环里直接 `groups[key].append(s)`。
