import sys
sys.setrecursionlimit(10000)


def prepare(masks, C):
    R = len(masks)
    col_rows = [0] * C
    for r in range(R):
        m = masks[r]
        bit = 1 << r
        while m:
            b = m & -m
            col_rows[b.bit_length() - 1] |= bit
            m ^= b
    conflict = [0] * R
    for r in range(R):
        m = masks[r]
        u = 0
        while m:
            b = m & -m
            u |= col_rows[b.bit_length() - 1]
            m ^= b
        conflict[r] = u
    return col_rows, conflict


def solve_one(masks, C, forced, forbidden, prep=None):
    """One exact cover containing `forced` rows, avoiding `forbidden`
    (both row-index bitmasks), or None. Bitmask Algorithm X: branch on
    the uncovered column with fewest candidate rows (MRV)."""
    full = (1 << C) - 1
    covered = 0
    chosen = []
    f = forced
    while f:
        b = f & -f
        r = b.bit_length() - 1
        f ^= b
        m = masks[r]
        if m & covered:
            return None
        covered |= m
        chosen.append(r)
    if covered == full:
        return chosen
    R = len(masks)
    # Rows usable at all: not forbidden/forced, non-empty, disjoint from forced.
    avail0 = 0
    for r in range(R):
        m = masks[r]
        if m and not (m & covered) and not ((forbidden | forced) >> r) & 1:
            avail0 |= 1 << r
    col_rows, conflict = prep if prep is not None else prepare(masks, C)
    dead = set()

    def rec(covered, avail):
        if covered == full:
            return []
        key = (covered, avail)
        if key in dead:
            return None
        # MRV column among uncovered.
        best_cands = 0
        best_n = 65
        unc = full & ~covered
        while unc:
            b = unc & -unc
            unc ^= b
            cands = avail & col_rows[b.bit_length() - 1]
            n = cands.bit_count()
            if n == 0:
                dead.add(key)
                return None
            if n < best_n:
                best_n = n
                best_cands = cands
                if n == 1:
                    break
        cands = best_cands
        while cands:
            b = cands & -cands
            cands ^= b
            r = b.bit_length() - 1
            got = rec(covered | masks[r], avail & ~conflict[r])
            if got is not None:
                got.append(r)
                return got
        dead.add(key)
        return None

    got = rec(covered, avail0)
    if got is None:
        return None
    return chosen + got


def solve_instance(masks, C):
    """Lexicographically smallest sorted exact cover, or None."""
    if C == 0:
        return []
    prep = prepare(masks, C)
    best = solve_one(masks, C, 0, 0, prep)
    if best is None:
        return None
    best = sorted(r for r in best if masks[r])
    if not best:
        return best
    best_set = set(best)
    # Greedy lex improvement: for each row i below the current maximum
    # that is not already in the best cover, test whether some cover
    # agrees with the best cover below i and also contains i. The first
    # index where two covers differ decides lex order, so a successful
    # test is a strict lex improvement; a failed test proves no cover
    # beats the current best at i. Rows conflicting with the forced
    # prefix are skipped without a search.
    i = 0
    while i < best[-1]:
        if i in best_set or not masks[i]:
            i += 1
            continue
        forced = 0
        covered = 0
        for r in best:
            if r < i:
                forced |= 1 << r
                covered |= masks[r]
        if masks[i] & covered:
            i += 1
            continue
        forbidden = ((1 << i) - 1) & ~forced
        got = solve_one(masks, C, forced | (1 << i), forbidden, prep)
        if got is not None:
            best = sorted(r for r in got if masks[r])
            best_set = set(best)
        i += 1
    # Empty rows before the last chosen row make the list lex smaller
    # (inserting a smaller index); empty rows after it would only extend
    # a prefix, which is lex larger, so they stay out.
    last = best[-1]
    return sorted(best + [r for r in range(last) if not masks[r]])


def parse(text):
    lines = text.splitlines()
    pos = 0
    n = len(lines)
    while pos < n and not lines[pos].strip():
        pos += 1
    if pos >= n:
        return []
    t = int(lines[pos].split()[0])
    pos += 1
    out = []
    for _ in range(t):
        while pos < n and not lines[pos].strip():
            pos += 1
        if pos >= n:
            break
        head = lines[pos].split()
        pos += 1
        R, C = int(head[0]), int(head[1])
        masks = []
        for _ in range(R):
            if pos >= n:
                masks.append(0)
                continue
            line = lines[pos].strip()
            pos += 1
            m = 0
            if line and line != "-":
                for tok in line.split():
                    m |= 1 << int(tok)
            masks.append(m)
        sol = solve_instance(masks, C)
        out.append("-1" if sol is None else " ".join(map(str, sol)))
    return out


def main():
    data = sys.stdin.read()
    if data.strip():
        sys.stdout.write("\n".join(parse(data)) + "\n")
        return
    # Fallback for the /input/<id>.in -> /output/<id>.out harness layout.
    import os
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                with open(os.path.join("/input", name)) as fh:
                    res = parse(fh.read())
                with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                    fh.write("\n".join(res) + "\n")


if __name__ == "__main__":
    main()
