# 1844. Replace All Digits with Characters

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 1844 |
| Problem ID | `leetcode:1844` |
| Difficulty | Easy |
| Topic | Strings |
| Link | [Problem Statement](https://leetcode.com/problems/replace-all-digits-with-characters/submissions/2216240881/?envType=daily-question&envId=2026-12-13) |
| Languages | `python` |
| Saved Date | 2026-12-13 |

## Problem Summary

You are given a **0-indexed** string `s` that has lowercase English letters in its **even** indices and digits in its **odd** indices.

You must perform an operation `shift(c, x)`, where `c` is a character and `x` is a digit, that returns the `x^th` character after `c`.

* For example, `shift('a', 5) = 'f'` and `shift('x', 0) = 'x'`.

For every **odd** index `i`, you want to replace the digit `s[i]` with the result of the `shift(s[i-1], s[i])` operation.

Return `s`* *after replacing all digits. It is **guaranteed** that* *`shift(s[i-1], s[i])`* *will never exceed* *`'z'`.

**Note** that `shift(c, x)` is **not** a preloaded function, but an operation *to be implemented* as part of the solution.

 

**Example 1:**

```
Input: s = "a1c1e1"
Output: "abcdef"
Explanation: The digits are replaced as follows:
- s[1] -&gt; shift('a',1) = 'b'
- s[3] -&gt; shift('c',1) = 'd'
- s[5] -&gt; shift('e',1) = 'f'
```

**Example 2:**

```
Input: s = "a1b2c3d4e"
Output: "abbdcfdhe"
Explanation: The digits are replaced as follows:
- s[1] -&gt; shift('a',1) = 'b'
- s[3] -&gt; shift('b',2) = 'd'
- s[5] -&gt; shift('c',3) = 'f'
- s[7] -&gt; shift('d',4) = 'h'
```

 

**Constraints:**

* `1 &lt;= s.length &lt;= 100`

* `s` consists only of lowercase English letters and digits.

* `shift(s[i-1], s[i]) &lt;= 'z'` for all **odd** indices `i`.

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `python` | Not documented | Not documented | — |

## Implementations

- [solution.py](./solution.py) — `python` (Default implementation)

<!-- dsasync:problem-readme -->
