import sys

def solve():
    input_data = sys.stdin.buffer.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    k = int(input_data[1])
    a = list(map(int, input_data[2:2+n]))

    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] ^ a[i]

    class CHT:
        def __init__(self):
            self.m = []
            self.b = []
            self.x = []

        def add(self, m, b):
            while self.m:
                if m == self.m[-1]:
                    if b <= self.b[-1]:
                        return
                    self.m.pop()
                    self.b.pop()
                    self.x.pop()
                    continue

                x_int = (self.b[-1] - b) / (m - self.m[-1])
                if self.x and x_int <= self.x[-1]:
                    self.m.pop()
                    self.b.pop()
                    self.x.pop()
                else:
                    self.x.append(x_int)
                    self.m.append(m)
                    self.b.append(b)
                    return

            self.m.append(m)
            self.b.append(b)
            self.x.append(float("-inf"))

        def query(self, q):
            import bisect
            cnt = bisect.bisect_right(self.x, q)
            idx = len(self.m) - 1 - cnt
            return self.m[idx] * q + self.b[idx]

    prev_dp = [0] * (n + 1)

    for _ in range(k):
        cht_dict = {}
        curr_dp = [0] * (n + 1)

        for i in range(1, n + 1):
            j = i - 1
            vj = pref[j]
            if vj not in cht_dict:
                cht_dict[vj] = CHT()
            cht_dict[vj].add(-2 * j, prev_dp[j] + j * j)

            val = curr_dp[i - 1]
            vi = pref[i]
            if vi in cht_dict:
                cand = cht_dict[vi].query(i) + i * i
                if cand > val:
                    val = cand
            curr_dp[i] = val

        prev_dp = curr_dp

    print(prev_dp[n])

if __name__ == "__main__":
    solve()
