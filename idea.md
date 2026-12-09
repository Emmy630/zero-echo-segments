# Idea

Use prefix XOR values. A segment `(j+1 ... i)` has XOR zero exactly when `prefix_xor[j] == prefix_xor[i]`.

Let `dp[t][i]` be the best score using at most `t` selected segments within the first `i` elements. The transition considers either skipping position `i`, or ending a valid segment at `i`:

`dp[t][i] = max(dp[t][i-1], max(dp[t-1][j] + (i-j)^2))`

over `j < i` with equal prefix XOR.

Expanding the square gives:

`dp[t-1][j] + i² - 2ij + j²`

For each prefix-XOR group, candidate `j` values can be represented as lines with slope `-2j` and intercept `dp[t-1][j] + j²`, queried at `x=i`. This motivates a convex-hull optimization.

This document records the intended optimization idea; the implementation still requires full judge validation.
