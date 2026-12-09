import sys

def solve():
    input_data = sys.stdin.buffer.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    k = int(input_data[1])
    a = [int(x) for x in input_data[2:2 + n]]

    px = [0] * (n + 1)
    for i in range(n):
        px[i + 1] = px[i] ^ a[i]

    unique_px = list(set(px))
    px_map = {val: i for i, val in enumerate(unique_px)}
    px_compressed = [px_map[val] for val in px]
    M = len(unique_px)

    cht_m = [[] for _ in range(M)]
    cht_c = [[] for _ in range(M)]
    g_prev = [0] * (n + 1)

    for _ in range(k):
        g_curr = [0] * (n + 1)

        for z in range(M):
            cht_m[z] = []
            cht_c[z] = []

        for i in range(1, n + 1):
            j = i - 1
            m = -2 * j
            c = g_prev[j] + j * j
            idx_j = px_compressed[j]

            ms = cht_m[idx_j]
            cs = cht_c[idx_j]

            while len(ms) >= 2:
                m1, c1 = ms[-2], cht_c[idx_j][-2]
                m2, c2 = ms[-1], cs[-1]
                if (c2 - c1) * (m2 - m) <= (c - c2) * (m1 - m2):
                    ms.pop()
                    cs.pop()
                else:
                    break

            ms.append(m)
            cs.append(c)

            idx_i = px_compressed[i]
            ms_i = cht_m[idx_i]
            cs_i = cht_c[idx_i]

            if ms_i:
                left, right = 0, len(ms_i) - 1
                while left < right:
                    mid = (left + right) >> 1
                    if i * (ms_i[mid] - ms_i[mid + 1]) >= cs_i[mid + 1] - cs_i[mid]:
                        right = mid
                    else:
                        left = mid + 1

                candidate = ms_i[left] * i + cs_i[left] + i * i
                g_curr[i] = max(g_curr[i - 1], candidate)
            else:
                g_curr[i] = g_curr[i - 1]

        g_prev = g_curr

    print(g_prev[n])

if __name__ == "__main__":
    solve()
