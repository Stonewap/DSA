# 3964. Minimum Lights to Illuminate a Road

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 3964 |
| Problem ID | `leetcode:3964` |
| Difficulty | Medium |
| Link | [Problem Statement](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/submissions/2226745553/?envType=daily-question&envId=2026-12-28) |
| Languages | `python` |
| Saved Date | 2026-12-28 |

## Problem Summary

You are given an integer array `lights` of length `n`, representing positions 0 through `n - 1` on a road.

For each position `i`:

* If `lights[i] = v`, where `v &gt; 0`, there is a working bulb at position `i` that **illuminates** every position from `max(0, i - v)` to `min(n - 1, i + v)`, inclusive.

* If `lights[i] = 0`, there is no working bulb at position `i`.

A position is **visible** if it is illuminated by **at least** one working bulb.

You may install **additional** bulbs at **any** positions. Each additional bulb installed at position `j` **illuminates** positions from `max(0, j - 1)` to `min(n - 1, j + 1)`, inclusive.

Return the minimum number of additional bulbs required to make **every** position on the road visible.

 

**Example 1:**

**Input:** lights = [0,0,0,0]

**Output:** 2

**Explanation:**

One optimal placement is:

* Install an additional bulb at position 1, illuminating positions `[0, 1, 2]`.

* Install an additional bulb at position 3, illuminating positions `[2, 3]`.

Therefore, the minimum number of additional bulbs required is 2.

**Example 2:**

**Input:** lights = [0,0,0,2,0]

**Output:** 1

**Explanation:**

* Since `lights[3] = 2`, the working bulb at position 3 illuminates positions `[1, 2, 3, 4]`.

* Installing an additional bulb at position 1 illuminates positions `[0, 1, 2]`, making every position visible.

* Therefore, the minimum number of additional bulbs required is 1.

 

**Constraints:**

* `1 &lt;= n == lights.length &lt;= 10^5`

* `0 &lt;= lights[i] &lt;= n`

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
