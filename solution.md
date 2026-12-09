# Solution Notes

The working candidate is `solution.py`, copied from Qwen Attempt 3.

It computes prefix XORs, compresses their values, and maintains a convex hull of lines for each prefix-XOR group during each DP layer.

For each index `i`, it inserts the candidate corresponding to `j=i-1`, queries the hull associated with `prefix_xor[i]`, and compares the resulting segment score with the option of carrying forward the previous DP value.

**Validation status:** The candidate was checked against a brute-force reference on the five included test cases. This is a limited check, not proof of correctness or acceptance on the full constraints.
