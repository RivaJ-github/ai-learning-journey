# [0128] Longest Consecutive Sequence

- Problem Link: https://leetcode.com/problems/longest-consecutive-sequence/
- Difficulty: Medium
- Tags: array, hash-table, union-find
- Date: 2026-07-07

## 1. Problem Summary

给定未排序整数数组 `nums`，找出数字**连续**的最长序列长度。

要求 **O(n)** 时间复杂度。

「连续」指数值相差 1，不要求元素在原数组中相邻。数组可含重复数。

示例：

```text
nums = [100,4,200,1,3,2]         => 4   # 序列 [1,2,3,4]
nums = [0,3,7,2,5,8,4,6,0,1]     => 9   # 序列 [0,1,2,3,4,5,6,7,8]
```

## 2. Core Idea

### 为什么不能先排序？

排序是 `O(n log n)`，不满足题目要求的 `O(n)`。

### 哈希集合 + 只从「序列起点」扩展

1. 把所有数放进 `set`，查找 `O(1)`。
2. 遍历 `set` 中的每个 `num`：
   - 若 `num - 1` 也在集合里，说明 `num` **不是**连续段起点，跳过。
   - 否则从 `num` 开始，不断检查 `num+1`、`num+2`… 是否在集合中，统计长度。
3. 取所有段长度的最大值。

```python
num_set = set(nums)
for num in num_set:
    if num - 1 not in num_set:      # 只从起点出发
        current = num
        length = 1
        while current + 1 in num_set:
            current += 1
            length += 1
        longest = max(longest, length)
```

### 为什么是 O(n)？

看似有嵌套 `while`，但每个数最多被内层循环访问**一次**（作为某段连续序列的一员）。所有 `while` 的总步数 ≤ `n`，均摊后整体仍是 `O(n)`。

### Edge cases

- 空数组：返回 `0`。
- 单元素：返回 `1`。
- 有重复值：用 `set` 去重，不影响结果。
- 负数、多个不相交连续段：照常处理，取最长段。

## 3. Complexity

- Time: `O(n)`。建 `set` 一次遍历；每个元素在内层 `while` 中最多被访问一次。
- Space: `O(n)`。哈希集合存储所有不同元素。

## 4. What I Learned / Pitfalls

- Learned:
  - 「连续序列」题不一定排序；**集合 + 起点判断** 是经典 `O(n)` 套路。
  - 关键剪枝：`num - 1 in set` 时跳过，避免从同一段中间重复计数。
  - 均摊分析很重要：内层 `while` 看起来是嵌套循环，但总工作量仍线性。
- Pitfalls:
  - 对每个 `num` 都向前向后扩展，会重复计算同一段，退化成 `O(n²)`。
  - 忘记用 `set` 去重，重复元素不影响答案但会浪费遍历。
  - 空数组应返回 `0`，不是 `1`。
  - 不要和「最长递增子序列（LIS）」混淆——那题不要求数值连续，且通常是 `O(n log n)`。

## 5. Alternative Approach (Optional)

- **排序后线性扫描**：先排序再去重，扫一遍统计连续段。好理解，但 `O(n log n)`，不满足本题要求。
- **并查集（Union-Find）**：把相邻数字合并，维护集合大小。可行 `O(n α(n))`，但实现比哈希集合法重。
