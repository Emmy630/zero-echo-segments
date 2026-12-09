# Zero Echo Segments

You are given an integer array `a` of length `n` and an integer `k`.

A non-empty contiguous segment is valid if the bitwise XOR of all its elements is zero.

Choose at most `k` pairwise-disjoint valid segments. A chosen segment of length `L` contributes `L²` points. Maximize the total score. Choosing no segments is allowed.

## Input
The first line contains `n` and `k` (`1 ≤ n ≤ 200000`, `1 ≤ k ≤ 20`).
The second line contains `n` integers, each in `[0, 2³⁰ - 1]`.

## Output
Print the maximum possible score.

## Sample
```text
5 2
1 1 5 2 2
```
```text
8
```
