# 1961. Check If String Is a Prefix of Array

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 1961 |
| Problem ID | `leetcode:1961` |
| Difficulty | Easy |
| Topic | Arrays |
| Link | [Problem Statement](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/submissions/2220615751/?envType=daily-question&envId=2026-12-19) |
| Languages | `python` |
| Saved Date | 2026-12-19 |

## Problem Summary

Given a string `s` and an array of strings `words`, determine whether `s` is a **prefix string** of `words`.

A string `s` is a **prefix string** of `words` if `s` can be made by concatenating the first `k` strings in `words` for some **positive** `k` no larger than `words.length`.

Return `true`* if *`s`* is a **prefix string** of *`words`*, or *`false`* otherwise*.

 

**Example 1:**

```
Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.
```

**Example 2:**

```
Input: s = "iloveleetcode", words = ["apples","i","love","leetcode"]
Output: false
Explanation:
It is impossible to make s using a prefix of arr.
```

 

**Constraints:**

* `1 &lt;= words.length &lt;= 100`

* `1 &lt;= words[i].length &lt;= 20`

* `1 &lt;= s.length &lt;= 1000`

* `words[i]` and `s` consist of only lowercase English letters.

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
