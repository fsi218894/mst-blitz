"""Minimum spanning tree weight (Kruskal) for the MST Blitz bounty.

Reads the single graph file in /input and writes the MST total weight
(or -1 when the graph is disconnected) to /output/<id>.out.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
weights 0 .. 2**62-1). The answer can exceed 2**63, so it is printed
as a plain decimal integer.
"""

import os
import sys


def solve() -> None:
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]

    with open(in_path, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    if n <= 1:
        total = 0
    else:
        # Edges as (weight, u, v) triples so a plain sort orders by weight.
        edges = [
            (nums[i + 2], nums[i], nums[i + 1])
            for i in range(2, 2 + 3 * m, 3)
        ]
        edges.sort()

        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            p = parent
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            ru = find(u)
            rv = find(v)
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
        if taken != need:
            total = -1

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    solve()
