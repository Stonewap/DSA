# 278. First Bad Version

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 278 |
| Problem ID | `leetcode:278` |
| Difficulty | Easy |
| Link | [Problem Statement](https://leetcode.com/problems/first-bad-version/submissions/2229672217/?envType=daily-question&envId=2027-01-01) |
| Languages | `python` |
| Saved Date | 2027-01-01 |

## Problem Summary

You are a product manager and currently leading a team to develop a new product. Unfortunately, the latest version of your product fails the quality check. Since each version is developed based on the previous version, all the versions after a bad version are also bad.

Suppose you have `n` versions `[1, 2, ..., n]` and you want to find out the first bad one, which causes all the following ones to be bad.

You are given an API `bool isBadVersion(version)` which returns whether `version` is bad. Implement a function to find the first bad version. You should minimize the number of calls to the API.

 

**Example 1:**

```
Input: n = 5, bad = 4
Output: 4
Explanation:
call isBadVersion(3) -&gt; false
call isBadVersion(5) -&gt; true
call isBadVersion(4) -&gt; true
Then 4 is the first bad version.
```

**Example 2:**

```
Input: n = 1, bad = 1
Output: 1
```

 

**Constraints:**

* `1 &lt;= bad &lt;= n &lt;= 2^31 - 1`

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
