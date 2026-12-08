"""Exact 0/1 knapsack solver, tuned for least CPU time.

Reads the single batch file in /input and writes one answer per case to
/output/<id>.out.  Method per case, chosen by shape:

* every usable item fits            -> sum of values (C-speed sums)
* tiny capacity, many items         -> group by weight, keep the best
                                       values per weight, exact bounded
                                       transition over the prefixes
* tiny capacity, few items          -> plain descending DP loop
* everything else                   -> Pareto frontier of nondominated
                                       (weight, value) pairs, encoded as
                                       single ints so merging is a C sort;
                                       if the frontier grows large and the
                                       capacity is modest, switch to a
                                       capacity DP seeded from the frontier

Items are processed heaviest-first, which keeps the frontier sparse.
Standard library only.
"""

import os

SHIFT = 45  # total value <= 20000 * 10**9 < 2**45
MASK = (1 << SHIFT) - 1


def pareto(items, cap):
    """Max value within cap via the nondominated frontier."""
    items.sort(reverse=True)
    front = [0]
    last = len(items) - 1
    for idx, (w, v) in enumerate(items):
        d = (w << SHIFT) + v
        lim = cap - w
        merged = sorted(front + [x + d for x in front if x >> SHIFT <= lim])
        nf = []
        best = -1
        for x in merged:
            y = x & MASK
            if y > best:
                nf.append(x)
                best = y
        front = nf
        if len(front) > 1500 and cap <= 30000 and idx < last:
            return dp_from_frontier(front, items[idx + 1:], cap)
    return front[-1] & MASK


def dp_from_frontier(front, rest, cap):
    """Capacity DP seeded with the frontier's stepwise value function."""
    dp = [0] * (cap + 1)
    prev_w = 0
    prev_v = 0
    for x in front:
        w = x >> SHIFT
        if w > prev_w:
            dp[prev_w:w] = [prev_v] * (w - prev_w)
            prev_w = w
        prev_v = x & MASK
    dp[prev_w:] = [prev_v] * (cap + 1 - prev_w)
    for w, v in rest:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[cap]


def grouped_cap(items, cap):
    """Exact solver for tiny capacities with very many items.

    For each weight only the best cap//weight values can ever be used;
    taking k of them is worth the sum of the k best (a prefix), and the
    transition tries every k, so the result stays exact.
    """
    buckets = [[] for _ in range(cap + 1)]
    for w, v in items:
        buckets[w].append(v)
    dp = [0] * (cap + 1)
    for w in range(1, cap + 1):
        lst = buckets[w]
        if not lst:
            continue
        lst.sort(reverse=True)
        top = lst[:cap // w]
        pref = [0]
        s = 0
        for v in top:
            s += v
            pref.append(s)
        kmax = len(top)
        ndp = dp[:]
        for c in range(w, cap + 1):
            best = dp[c]
            k = c // w
            if k > kmax:
                k = kmax
            base = c
            for kk in range(1, k + 1):
                base -= w
                val = dp[base] + pref[kk]
                if val > best:
                    best = val
            ndp[c] = best
        dp = ndp
    return dp[cap]


def dp_small(items, cap):
    dp = [0] * (cap + 1)
    for w, v in items:
        for c in range(cap, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[cap]


def solve_case(ws, vs, cap):
    if cap == 0 or not ws:
        return 0
    if sum(ws) <= cap:
        return sum(vs)
    items = [(w, v) for w, v in zip(ws, vs) if w <= cap and v]
    if not items:
        return 0
    if sum(w for w, _ in items) <= cap:
        return sum(v for _, v in items)
    if cap <= 250:
        if len(items) > 400:
            return grouped_cap(items, cap)
        return dp_small(items, cap)
    return pareto(items, cap)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    out = []
    pos = 1
    for _ in range(nums[0]):
        n = nums[pos]
        cap = nums[pos + 1]
        pos += 2
        end = pos + 2 * n
        out.append(str(solve_case(nums[pos:end:2], nums[pos + 1:end:2], cap)))
        pos = end
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
