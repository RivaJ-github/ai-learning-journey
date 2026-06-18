# [0001] Two Sum

- Problem Link: https://leetcode.com/problems/two-sum/
- Difficulty: Easy
- Tags: array,hash-table
- Date: 2026-04-26

## 1. Problem Summary

给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。

你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。

你可以按任意顺序返回答案。

## 2. Core Idea

- Key data structure(s): Python 字典（HashMap），存储 `值 -> 下标`。
- Why this approach works: 遍历到 `nums[i] = x` 时，只需检查 `target - x` 是否已经出现过。若出现，直接返回对应下标和 `i`。这样每个元素只处理一次。
- Edge cases:
  - 数组包含重复值（如 `[3,3]`）。
  - 存在负数与 0（如 `[-3,4,3,90]`）。
  - 同一个元素不能被重复使用（先查后存可避免）。

## 3. Complexity

- Brute Force (`solution.py`):
  - Time: `O(n^2)`
  - Space: `O(1)`
- HashMap (`solution_optimized.py`):
  - Time: `O(n)`
  - Space: `O(n)`

## 4. What I Learned / Pitfalls

- Learned:
  - Two Sum 的关键是“用空间换时间”。
  - 哈希表把查找补数从线性查找降到均摊常数时间。
- Pitfalls:
  - 把当前元素先存再查，会误用同一元素。
  - 忘记处理重复值导致返回错误索引。

## 5. Alternative Approach (Optional)
- 排序 + 双指针也可以做数值匹配，但需要保留原下标，代码更复杂；整体复杂度通常是 `O(n log n)`，不如哈希表方案直接。

