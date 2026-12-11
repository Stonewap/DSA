# 3983. Subsequence After One Replacement

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 3983 |
| Problem ID | `leetcode:3983` |
| Difficulty | Medium |
| Topic | Two-Pointers |
| Link | [Problem Statement](https://leetcode.com/problems/subsequence-after-one-replacement/submissions/2214868369/?envType=daily-question&envId=2026-12-11) |
| Languages | `python` |
| Saved Date | 2026-12-11 |

## Problem Summary

You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose **at most** one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a  of `t`; otherwise, return `false`.

 

**Example 1:**

**Input:** s = "cat", t = "chat"

**Output:** true

**Explanation:**

* Replace `s[1]` from `'a'` to `'h'`. The resulting string is `"cht"`.

* `"cht"` is a subsequence of `"chat"` because we can match `'c'`, `'h'`, and `'t'` in order.

**Example 2:**

**Input:** s = "plane", t = "apple"

**Output:** false

**Explanation:**

* The characters `'p'`, `'l'`, and `'e'` can be matched in `t`, but the remaining characters cannot be matched while preserving the required order.

* Even after replacing any one character in `s`, it is impossible to make `s` a subsequence of `t`.

 

**Constraints:**

* `1 &lt;= s.length, t.length &lt;= 10^5`

* `s` and `t` consist only of lowercase English letters.

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
