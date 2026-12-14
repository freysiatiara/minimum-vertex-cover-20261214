import os

BITS = [1 << i for i in range(40)]


def mis_branch(adj, mask):
    """Maximum independent set size by leaf reduction + max-degree branching."""
    closed = [a | BITS[v] for v, a in enumerate(adj)]

    def mis(mask):
        add = 0
        while mask:
            m = mask
            bv = 0
            bd = -1
            while m:
                b = m & -m
                v = b.bit_length() - 1
                d = (adj[v] & mask).bit_count()
                if d < 2:
                    add += 1
                    mask &= ~closed[v]
                    break
                if d > bd:
                    bd = d
                    bv = v
                m ^= b
            else:
                rest = mask & ~BITS[bv]
                take = 1 + mis(rest & ~adj[bv])
                skip = mis(rest)
                return add + (take if take >= skip else skip)
        return add

    return mis(mask)


def mis_clique(adj, n, mask, verts):
    """Maximum independent set = maximum clique of the complement graph,
    solved by bitset branch and bound with a greedy colouring bound."""
    full = (1 << n) - 1
    hadj = [0] * n
    for v in verts:
        hadj[v] = full ^ adj[v] ^ BITS[v]
    pairs = [(adj[v].bit_count(), v) for v in verts]
    pairs.sort()
    mm = mask
    best = 0
    for _, v in pairs:
        if mm & BITS[v]:
            best += 1
            mm &= ~(adj[v] | BITS[v])

    def expand(size, cand):
        nonlocal best
        vs = []
        cols = []
        p = cand
        color = 0
        while p:
            color += 1
            avail = p
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                vs.append(v)
                cols.append(color)
                p &= ~b
                avail &= ~b
                avail &= ~hadj[v]
        for i in range(len(vs) - 1, -1, -1):
            if size + cols[i] <= best:
                return
            v = vs[i]
            new = cand & hadj[v]
            if new:
                expand(size + 1, new)
            elif size + 1 > best:
                best = size + 1
            cand &= ~BITS[v]

    expand(0, mask)
    return best


def solve_one(adj, n):
    remaining = (1 << n) - 1
    alpha = 0
    while remaining:
        start = remaining & -remaining
        seen = start
        cur = start
        while cur:
            nb = 0
            f = cur
            while f:
                b = f & -f
                nb |= adj[b.bit_length() - 1]
                f ^= b
            cur = nb & remaining & ~seen
            seen |= cur
        remaining &= ~seen
        cn = seen.bit_count()
        if cn == 1:
            alpha += 1
            continue
        verts = []
        deg_sum = 0
        dmin = 99
        dmax = -1
        m = seen
        while m:
            b = m & -m
            v = b.bit_length() - 1
            verts.append(v)
            d = adj[v].bit_count()
            deg_sum += d
            if d < dmin:
                dmin = d
            if d > dmax:
                dmax = d
            m ^= b
        avg = deg_sum / cn
        if avg < 4.0 or (avg < 6.0 and dmax - dmin > 2):
            alpha += mis_branch(adj, seen)
        else:
            alpha += mis_clique(adj, n, seen, verts)
    return n - alpha


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 1
    answers = []
    bits = BITS
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        end = pos + 2 * m
        while pos < end:
            u = nums[pos]
            v = nums[pos + 1]
            pos += 2
            adj[u] |= bits[v]
            adj[v] |= bits[u]
        answers.append(str(solve_one(adj, n)))
    out_path = os.path.join(
        out_dir, name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    )
    with open(out_path, "w") as f:
        f.write("\n".join(answers) + "\n")
    os.chmod(out_path, 0o644)


main()
