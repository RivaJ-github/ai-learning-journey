# [0217] Contains Duplicate

- Problem Link: https://leetcode.com/problems/contains-duplicate/
- Difficulty: Easy
- Tags: array,hash-table
- Date: 2026-04-27

## 1. Problem Summary

给定整数数组 `nums`，判断数组中是否存在重复元素。  
如果任意一个值在数组中出现至少两次，返回 `True`；否则返回 `False`。

## 2. Core Idea

- Key data structure(s): 哈希表（或哈希集合）。
- Why this approach works: 遍历数组时记录已经见过的数字；若当前数字已存在于哈希表中，说明出现重复，立即返回 `True`。
- Edge cases:
  - 空数组：返回 `False`
  - 只有一个元素：返回 `False`
  - 包含负数或 0：逻辑不变

## 3. Complexity

- Time: `O(n)`，每个元素均摊常数时间查询/插入。
- Space: `O(n)`，最坏情况下所有元素都不同，需要存下全部元素。

## 4. What I Learned / Pitfalls

- Learned:
  - 这是典型“用空间换时间”的题型。
  - 一旦找到重复即可提前结束，没必要遍历完整数组。
- Pitfalls:

## 5. Alternative Approach (Optional)

- 排序后检查相邻元素是否相等：
  - Time: `O(n log n)`
  - Space: 取决于排序实现（Python `sorted` 额外空间通常不是 `O(1)`）
