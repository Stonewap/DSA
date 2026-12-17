# 3872. Longest Arithmetic Sequence After Changing At Most One Element

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 3872 |
| Problem ID | `leetcode:3872` |
| Difficulty | Medium |
| Topic | Arrays |
| Link | [Problem Statement](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/submissions/2219262979/?envType=daily-question&envId=2026-12-17) |
| Languages | `python` |
| Saved Date | 2026-12-17 |

## Problem Summary

You are given an integer array `nums`.

A  is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

 

**Example 1:**

**Input:** nums = [9,7,5,10,1]

**Output:** 5

**Explanation:**

* Replace `nums[3] = 10` with 3. The array becomes `[9, 7, 5, 3, 1]`.

* Select the subarray `[**9, 7, 5, 3, 1**]`, which is arithmetic because consecutive elements have a common difference of -2.

**Example 2:**

**Input:** nums = [1,2,6,7]

**Output:** 3

**Explanation:**

* Replace `nums[0] = 1` with -2. The array becomes `[-2, 2, 6, 7]`.

* Select the subarray `[**-2, 2, 6**, 7]`, which is arithmetic because consecutive elements have a common difference of 4.

 

**Constraints:**

* `4 &lt;= nums.length &lt;= 10^5`

* `1 &lt;= nums[i] &lt;= 10^5`

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
