# 2667. Create Hello World Function

| Field | Value |
| :--- | :--- |
| Platform | LeetCode |
| Problem Number | 2667 |
| Problem ID | `leetcode:2667` |
| Difficulty | Easy |
| Link | [Problem Statement](https://leetcode.com/problems/create-hello-world-function/submissions/2224097370/?envType=study-plan-v2&envId=30-days-of-javascript) |
| Languages | `javascript` |
| Saved Date | 2026-12-24 |

## Problem Summary

Write a function `createHelloWorld`. It should return a new function that always returns `"Hello World"`.
 

**Example 1:**

```
Input: args = []
Output: "Hello World"
Explanation:
const f = createHelloWorld();
f(); // "Hello World"

The function returned by createHelloWorld should always return "Hello World".
```

**Example 2:**

```
Input: args = [{},null,42]
Output: "Hello World"
Explanation:
const f = createHelloWorld();
f({}, null, 42); // "Hello World"

Any arguments could be passed to the function but it should still always return "Hello World".
```

 

**Constraints:**

* `0 &lt;= args.length &lt;= 10`

## Approaches & Complexity

| Approach | Language | Time | Space | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Default implementation | `javascript` | Not documented | Not documented | — |

## Implementations

- [solution.js](./solution.js) — `javascript` (Default implementation)

<!-- dsasync:problem-readme -->
