# [0169] Majority Element

- Problem Link: https://leetcode.com/problems/majority-element/
- Difficulty: Easy
- Tags: array, hash-table, divide-and-conquer, sorting, counting
- Date: 2026-07-03

## 1. Problem Summary

给定一个大小为 `n` 的数组 `nums`，返回其中的**多数元素**（出现次数**严格大于** `n / 2` 的元素）。

题目保证多数元素一定存在。

示例：

```text
nums = [3,2,2]           => 2
nums = [2,2,1,1,1,2,2]   => 2
```

## 2. Core Idea

### 常规做法对比

| 方法 | 时间 | 空间 |
|---|---|---|
| 哈希表计数 | `O(n)` | `O(n)` |
| 排序后取中位数 | `O(n log n)` | `O(1)` 或 `O(n)` |
| **Boyer-Moore 投票** | `O(n)` | `O(1)` |

### Boyer-Moore 投票算法

维护两个变量：

- `candidate`：当前“疑似众数”
- `count`：当前候选的“净票数”

遍历数组：

1. 若 `count == 0`，把当前元素设为 `candidate`。
2. 若当前元素等于 `candidate`，`count += 1`；否则 `count -= 1`。

直觉：众数出现次数超过一半，和其他所有数“抵消”后，众数仍会剩下。

### 正确性（归纳思路）

设众数为 `maj`。遍历到第 `i` 位时，可以证明 `count` 恰好等于「前 `i` 位中 `maj` 的个数 − 非 `maj` 的个数」；且若该差值 `> 0`，则 `candidate == maj`，否则 `candidate != maj`。

题目保证最终 `maj` 的个数多于非 `maj`，所以遍历结束后 `candidate` 就是众数。

### 算法

```python
candidate = nums[0]
count = 0
for num in nums:
    if count == 0:
        candidate = num
    if num == candidate:
        count += 1
    else:
        count -= 1
return candidate
```

### Edge cases

- 只有一个元素：直接返回该元素。
- 全部相同：任意元素都是众数。
- 含负数：算法对符号无关，照样成立。

## 3. Complexity

- Time: `O(n)`，只遍历一次。
- Space: `O(1)`，只用 `candidate` 和 `count`。

## 4. What I Learned / Pitfalls

- Learned:
  - “超过半数”这类约束，可以想到**抵消**思想：不同元素两两抵消，最后剩下的就是众数。
  - Boyer-Moore 投票很高效，但正确性需要归纳/反证，不能只看代码像不像。
  - 排序取中位数也成立（众数排序后一定在中间），但时间更慢。
- Pitfalls:
  - 这题**保证**多数元素存在；若没有这个前提，投票结束后还要再数一遍 `candidate` 的出现次数。
  - `count == 0` 时要**先**更新 `candidate`，再进入本轮的加减逻辑。
  - 不要把“出现次数最多”和“超过 `n/2`”混淆——后者更强，所以中位数法和投票法才都适用。

## 5. Alternative Approach (Optional)

- **哈希表**：`Counter` 或 `dict` 统计频次，找次数 `> n // 2` 的数。最直观，但多占 `O(n)` 空间。
- **排序**：排好后返回 `nums[n // 2]`。简单，复杂度 `O(n log n)`。
