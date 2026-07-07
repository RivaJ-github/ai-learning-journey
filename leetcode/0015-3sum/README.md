# [0015] 3Sum

- Problem Link: https://leetcode.com/problems/3sum/
- Difficulty: Medium
- Tags: array, two-pointers, sorting
- Date: 2026-07-06

## 1. Problem Summary

给定整数数组 `nums`，找出所有和为 `0` 的**不重复三元组** `[nums[i], nums[j], nums[k]]`。

要求：`i != j != k`，且三元组内部顺序不限，但结果中不能出现重复的三元组。

示例：

```text
nums = [-1,0,1,2,-1,-4]  => [[-1,-1,2],[-1,0,1]]
nums = [0,1,1]           => []
nums = [0,0,0]           => [[0,0,0]]
```

## 2. Core Idea

### 为什么先排序？

排序后可以用双指针在 `O(n)` 内找「两数之和」，整体 `O(n²)`。同时，相同数字会相邻，便于**跳过重复元素**去重。

### 算法框架

1. 将 `nums` 排序。
2. 固定最左指针 `i`（第一个数），在 `[i+1, n-1]` 上用双指针 `L`、`R` 找两数之和等于 `-nums[i]`。
3. 根据三数之和与 `0` 的比较移动 `L` 或 `R`：
   - `== 0`：记录三元组，`L++`，`R--`，并跳过重复的 `L`、`R`。
   - `< 0`：`L++`（需要更大的数）。
   - `> 0`：`R--`（需要更小的数）。
4. 每轮 `i++` 后，跳过与上一轮相同的 `nums[i]`，避免重复三元组。

### 剪枝

若 `nums[i] > 0`，后面都是非负数，三数之和不可能为 `0`，直接 `break`。

### 去重要点

三处都要跳过重复值：

| 位置 | 时机 |
|---|---|
| 固定 `i` | `i` 前进后，若 `nums[i] == nums[i-1]` 则继续 `i++` |
| 左指针 `L` | 找到一组解或 `L++` 后，跳过相同 `nums[L]` |
| 右指针 `R` | 找到一组解或 `R--` 后，跳过相同 `nums[R]` |

### Edge cases

- 长度 `< 3`：直接返回 `[]`。
- 全正或全负且无法凑零：返回 `[]`。
- 大量重复（如 `[0,0,0,0]`）：只应输出一个 `[0,0,0]`。
- 含多个合法三元组：都要收集，但不能重复。

## 3. Complexity

- Time: `O(n²)`。排序 `O(n log n)`，外层 `i` 遍历 `O(n)`，内层双指针 `O(n)`。
- Space: `O(1)` 额外空间（不计排序和输出）。排序若算 `O(log n)` 栈空间，整体仍视为近似 `O(1)`。

## 4. What I Learned / Pitfalls

- Learned:
  - 「三数之和」是「两数之和 + 固定一端」的经典模板，排序 + 双指针是标准解法。
  - 去重不能只靠 `set`，要在指针移动时**跳过相邻重复值**，才能保持 `O(n²)`。
  - `nums[i] > 0` 时可以提前结束，是简单有效的剪枝。
  - LeetCode 的「返回列表」题，默认用 **`list` + `append`** 收集结果即可；不必为了「看起来专业」而换成 NumPy。
- Pitfalls:
  - 只去重 `i` 不够，`L`、`R` 在移动后也要跳过重复。
  - 找到一组解后必须 `L++` 且 `R--`，不能只移动一边，否则会死循环或漏解。
  - 结果三元组顺序不限，但 LeetCode 要求不重复；测试时建议先排序再比较。
  - 不要把这题和 [0167 Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) 混淆——那题只要找一对，且数组已有序。
  - **实战踩坑：用 `ndarray` + `np.vstack` 拼解会超时。** 我一开始把结果建成 NumPy 数组，每找到一组解就 `vstack` 一次。`vstack` 每次都会**分配新数组并拷贝已有全部行**，单次 `O(k)`（`k` 为当前解的个数）；解多时总开销接近 `O(k²)`，复杂用例直接 TLE。正确写法是 `result.append([a, b, c])`，`list.append` 均摊 `O(1)`，最后一次性返回即可。

    ```python
    # 慢：每次 vstack 都拷贝整个结果
    result = np.empty((0, 3), dtype=int)
    result = np.vstack([result, [a, b, c]])

    # 快：list 追加，最后返回
    result = []
    result.append([a, b, c])
    return result
    ```

    本质是对 Python `list` 的追加语义不熟，误把 NumPy 的「拼接」当成了常规写法。

## 5. Alternative Approach (Optional)

- **哈希表（固定 i）**：对每个 `i`，用 `set` 或 `dict` 在右侧找 `-nums[i]-nums[j]`。可行但去重更麻烦，空间 `O(n)`。
- **暴力枚举**：三层循环 + `set` 去重，`O(n³)`，仅用于理解题意。
