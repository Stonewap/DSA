# 1572. Matrix Diagonal Sum

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 1572 |
| Problem ID | `leetcode:1572` |
| Difficulty | Easy |
| Topic | Matrix |
| Link | [Problem Statement](https://leetcode.com/problems/matrix-diagonal-sum/submissions/2217766532/) |
| Languages | `python` |
| Saved Date | 2026-12-15 |

## Problem Summary

Given a square matrix `mat`, return the sum of the matrix diagonals.

Only include the sum of all the elements on the primary diagonal and all the elements on the secondary diagonal that are not part of the primary diagonal.

 

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/08/14/sample_1911.png)

```
Input: mat = [[1,2,3],
              [4,5,6],
              [7,8,9]]
Output: 25
Explanation: Diagonals sum: 1 + 5 + 9 + 3 + 7 = 25
Notice that element mat[1][1] = 5 is counted only once.
```

**Example 2:**

```
Input: mat = [[1,1,1,1],
              [1,1,1,1],
              [1,1,1,1],
              [1,1,1,1]]
Output: 8
```

**Example 3:**

```
Input: mat = [[5]]
Output: 5
```

 

**Constraints:**

* `n == mat.length == mat[i].length`

* `1 &lt;= n &lt;= 100`

* `1 &lt;= mat[i][j] &lt;= 100`

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
