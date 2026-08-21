# [0167] Two Sum II - Input Array Is Sorted

- Problem Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
- Difficulty: Medium
- Tags: two-pointers, array
- Date: 2026-08-07

## 1. Problem Summary

给定一个**已按非递减顺序排列**的整数数组 `numbers` 和一个目标值 `target`，找出数组中两个数使得它们之和等于 `target`。

返回这两个数的下标（**1-indexed**），下标1必须小于下标2。

示例：

```text
numbers = [2,7,11,15], target = 9   => [1,2]  # 2 + 7 = 9
numbers = [2,3,4],     target = 6    => [1,3]  # 2 + 4 = 6
numbers = [-1,0],      target = -1   => [1,2]  # -1 + 0 = -1
```

## 2. Core Idea

### 双指针法（标准解法）

利用数组**已排序**这一性质：

1. 左指针 `i` 指向开头，右指针 `j` 指向末尾。
2. 计算 `sum = numbers[i] + numbers[j]`：
   - `sum == target`：找到答案，返回 `[i+1, j+1]`（转为 1-indexed）。
   - `sum > target`：和太大，右指针左移（`j -= 1`）以减小和。
   - `sum < target`：和太小，左指针右移（`i += 1`）以增大和。
3. 题目保证有唯一解，循环必然返回。

```python
i, j = 0, len(numbers) - 1
while i < j:
    tmp = numbers[i] + numbers[j]
    if tmp == target:
        return [i + 1, j + 1]
    elif tmp > target:
        j -= 1
    else:
        i += 1
```

### Edge cases

- 数组长度为 2：直接返回 `[1, 2]`。
- 含负数：排序性质依然成立，双指针逻辑不变。
- target 为负数：同样适用。

## 3. Complexity

- Time: `O(n)`，两个指针总共最多移动 `n` 步。
- Space: `O(1)`，仅用常数个变量。

## 4. What I Learned / Pitfalls

- Learned:
  - 排序数组的 Two Sum 问题，双指针是最优解（哈希表方法无法利用排序性质）。
  - 注意返回的是 **1-indexed** 下标，代码中需 `+1`。
- Pitfalls:
  - 忘记将 0-indexed 转为 1-indexed。
  - 未利用"已排序"条件而使用暴力 `O(n²)` 或哈希表 `O(n)` 额外空间。

## 5. Alternative Approach (Optional)

- **哈希表法**：遍历数组，对每个元素检查 `target - num` 是否已在哈希表中。时间 `O(n)`，空间 `O(n)`。未利用排序性质，不如双指针优雅。
- **二分查找**：对每个元素 `numbers[i]`，在 `numbers[i+1:]` 中二分查找 `target - numbers[i]`。时间 `O(n log n)`，空间 `O(1)`。