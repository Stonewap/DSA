# 3894. Traffic Signal Color

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 3894 |
| Problem ID | `leetcode:3894` |
| Difficulty | Easy |
| Link | [Problem Statement](https://leetcode.com/problems/traffic-signal-color/submissions/2226746405/?envType=daily-question&envId=2026-12-27) |
| Languages | `python` |
| Saved Date | 2026-12-28 |

## Problem Summary

You are given an integer `timer` representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:

* If `timer == 0`, the signal is `"Green"`

* If `timer == 30`, the signal is `"Orange"`

* If `30 &lt; timer &lt;= 90`, the signal is `"Red"`

Return the current state of the signal. If none of the above conditions are met, return `"Invalid"`.

 

**Example 1:**

**Input:** timer = 60

**Output:** "Red"

**Explanation:**

Since `timer = 60`, and `30 &lt; timer &lt;= 90`, the answer is `"Red"`.

**Example 2:**

**Input:** timer = 5

**Output:** "Invalid"

**Explanation:**

Since `timer = 5`, it does not satisfy any of the given conditions, the answer is `"Invalid"`.

 

**Constraints:**

* `0 &lt;= timer &lt;= 1000`

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
