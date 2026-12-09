import sys
from collections import defaultdict

class CHT:
    def __init__(self):
        self.lines = []
        self.ptr = 0

    def add(self, m, c):
        line = (m, c)
        while len(self.lines) >= 2:
            l1 = self.lines[-2]
            l2 = self.lines[-1]
            l3 = line
            if (l2[1] - l1[1]) * (l2[0] - l3[0]) >= (l3[1] - l2[1]) * (l1[0] - l2[0]):
                self.lines.pop()
            else:
                break
        self.lines.append(line)
        if self.ptr >= len(self.lines):
            self.ptr = len(self.lines) - 1

    def query(self, x):
        while self.ptr + 1 < len(self.lines):
            m1, c1 = self.lines[self.ptr]
            m2, c2 = self.lines[self.ptr + 1]
            if m2 * x + c2 >= m1 * x + c1:
                self.ptr += 1
            else:
                break
        m, c = self.lines[self.ptr]
        return m * x + c

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, k = data[0], data[1]
    a = data[2:2+n]

    px = [0] * (n + 1)
    for i in range(1, n + 1):
        px[i] = px[i - 1] ^ a[i - 1]

    g_prev = [0] * (n + 1)

    for _ in range(k):
        g_curr = [0] * (n + 1)
        chts = defaultdict(CHT)

        for i in range(1, n + 1):
            j = i - 1
            chts[px[j]].add(-2 * j, g_prev[j] + j * j)

            best = g_curr[i - 1]
            cht = chts[px[i]]
            if cht.lines:
                best = max(best, i * i + cht.query(i))
            g_curr[i] = best

        g_prev = g_curr

    print(g_prev[n])

if __name__ == "__main__":
    main()
