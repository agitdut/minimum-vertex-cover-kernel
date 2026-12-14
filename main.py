import os
import sys

sys.setrecursionlimit(10000)


def cover_branch(adj, n):
    memo = {}

    def solve(mask):
        got = memo.get(mask)
        if got is not None:
            return got
        add = 0
        m = mask
        while True:
            changed = False
            mm = m
            while mm:
                lsb = mm & -mm
                v = lsb.bit_length() - 1
                mm ^= lsb
                nb = adj[v] & m
                if nb == 0:
                    m ^= lsb
                    changed = True
                elif nb & (nb - 1) == 0:
                    m &= ~(lsb | nb)
                    add += 1
                    changed = True
                    break
            if not changed:
                break
        if m == 0:
            memo[mask] = add
            return add
        best_v = -1
        best_d = -1
        mm = m
        while mm:
            lsb = mm & -mm
            v = lsb.bit_length() - 1
            mm ^= lsb
            d = (adj[v] & m).bit_count()
            if d > best_d:
                best_d = d
                best_v = v
        nb = adj[best_v] & m
        a = best_d + solve(m & ~(nb | (1 << best_v)))
        b = 1 + solve(m & ~(1 << best_v))
        ans = add + (a if a < b else b)
        memo[mask] = ans
        return ans

    return solve((1 << n) - 1)


def cover_dense(adj, n):
    full = (1 << n) - 1
    cadj = [full & ~adj[i] & ~(1 << i) for i in range(n)]
    best = [0]

    def expand(cands, depth):
        # Greedy coloring of the complement graph gives an upper bound
        # on the clique (independent set) still reachable.
        order = []
        colors = []
        rest = cands
        color = 0
        while rest:
            color += 1
            avail = rest[:]
            while avail:
                v = avail.pop()
                order.append(v)
                colors.append(color)
                rest.remove(v)
                cv = cadj[v]
                avail = [u for u in avail if not (cv >> u) & 1]
        for i in range(len(order) - 1, -1, -1):
            if depth + colors[i] <= best[0]:
                return
            v = order[i]
            cv = cadj[v]
            new = [u for u in order[:i] if (cv >> u) & 1]
            if new:
                expand(new, depth + 1)
            elif depth + 1 > best[0]:
                best[0] = depth + 1

    verts = sorted(range(n), key=lambda x: cadj[x].bit_count())
    # Seed the bound with a greedy clique so weak branches prune early.
    pool = verts[:]
    seed = 0
    while pool:
        v = pool.pop()
        seed += 1
        cv = cadj[v]
        pool = [u for u in pool if (cv >> u) & 1]
    best[0] = seed
    expand(verts, 0)
    return n - best[0]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = data[pos]
        m = data[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = data[pos]
            v = data[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        if n == 0 or m == 0:
            out.append("0")
        elif n >= 25 and m > 3 * n:
            out.append(str(cover_dense(adj, n)))
        else:
            out.append(str(cover_branch(adj, n)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
