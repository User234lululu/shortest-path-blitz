import os
import sys
from heapq import heappush, heappop


def solve_from_bytes(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))
    # group queries by source
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, qi)]
        else:
            lst.append((t, qi))
    ans = [0] * q
    dist = [0] * n
    seen = [0] * n
    need = [0] * n
    mark = 0
    push = heappush
    pop = heappop
    for s, qlist in by_src.items():
        mark += 1
        # distinct targets -> positions asking for them
        tgt = {}
        for t, qi in qlist:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)
        left = len(tgt)
        for t in tgt:
            need[t] = mark
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if seen[u] != mark or d != dist[u]:
                continue
            if need[u] == mark:
                for qi in tgt[u]:
                    ans[qi] = d
                need[u] = 0
                left -= 1
                if not left:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = mark
                    push(heap, (nd, v))
        if left:
            for u in tgt:
                if need[u] == mark:
                    for qi in tgt[u]:
                        ans[qi] = -1
    return ans


def main():
    in_dir = "/input"
    out_dir = "/output"
    if os.path.isdir(in_dir):
        files = os.listdir(in_dir)
        in_file = files[0]
        stem = in_file[:-3] if in_file.endswith(".in") else in_file
        with open(os.path.join(in_dir, in_file), "rb") as f:
            data = f.read()
        ans = solve_from_bytes(data)
        out_path = os.path.join(out_dir, stem + ".out")
        with open(out_path, "w") as f:
            f.write("\n".join(str(a) for a in ans))
            f.write("\n")
    else:
        data = sys.stdin.buffer.read()
        ans = solve_from_bytes(data)
        sys.stdout.write("\n".join(str(a) for a in ans))
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
