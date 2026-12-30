#!/usr/bin/env python3
"""Independent verification suite for Erdős Problem #182 (Theorems 1, 2, and 3).

Pure Python 3 standard library. Does not use `assert`. Uses completely
independent algorithms from `verify_all.py`:
  - Max-flow (Edmonds-Karp) k-regular bipartite subgraph detector over vertex
    subsets A' x B' (not neighborhood-type backtracking)
  - Complete 2^(a*b) brute-force bipartite graph enumeration for small (a, b)
  - Direct Tutte parity-refined condition (*) evaluator cross-checked against
    exact Tutte-split / DFS 2-factor solver on 120 random loopless multigraphs
  - Exhaustive Regime 2 & 3 verification (f + sum n_u >= 1) at a=5, k=3
  - Sharpness witnesses for Lemma 4.2 at k=3 and k=5
Includes explicit positive and negative controls.
"""

import random
import sys
import time
from collections import deque
from itertools import combinations


class Recorder:
    def __init__(self):
        self.passed = 0
        self.failed = 0

    def check(self, name, cond, detail=""):
        if cond:
            self.passed += 1
            print(f"[PASS] {name}" + (f" ({detail})" if detail else ""))
        else:
            self.failed += 1
            print(f"[FAIL] {name}" + (f" ({detail})" if detail else ""))


# ---------------------------------------------------------------------------
# Independent k-regular bipartite detector via Edmonds-Karp max-flow
# ---------------------------------------------------------------------------
def has_k_factor_flow(a_sub, b_sub, adj_masks, k):
    """Test whether bipartite graph on a_sub x b_sub (|a_sub|=|b_sub|=r) has a k-factor.

    Uses Edmonds-Karp max-flow: source -> a_sub (cap k), a_sub -> b_sub (cap 1 per edge),
    b_sub -> sink (cap k). Exists iff max flow == r * k.
    """
    r = len(a_sub)
    src = 0
    sink = 2 * r + 1
    n_nodes = 2 * r + 2
    cap = [[0] * n_nodes for _ in range(n_nodes)]
    adj = [[] for _ in range(n_nodes)]

    def add_edge(u, v, c):
        cap[u][v] = c
        adj[u].append(v)
        adj[v].append(u)

    for i in range(r):
        add_edge(src, 1 + i, k)
        add_edge(1 + r + i, sink, k)
    for j, b_idx in enumerate(b_sub):
        mask = adj_masks[b_idx]
        for i, a_idx in enumerate(a_sub):
            if (mask >> a_idx) & 1:
                add_edge(1 + i, 1 + r + j, 1)

    flow = 0
    target = r * k
    while flow < target:
        parent = [-1] * n_nodes
        parent[src] = src
        q = deque([src])
        while q and parent[sink] == -1:
            u = q.popleft()
            for v in adj[u]:
                if parent[v] == -1 and cap[u][v] > 0:
                    parent[v] = u
                    q.append(v)
        if parent[sink] == -1:
            break
        aug = target - flow
        v = sink
        while v != src:
            u = parent[v]
            if cap[u][v] < aug:
                aug = cap[u][v]
            v = u
        v = sink
        while v != src:
            u = parent[v]
            cap[u][v] -= aug
            cap[v][u] += aug
            v = u
        flow += aug
    return flow == target


def has_k_regular_flow(a, adj_masks, k):
    """Exact detector for k-regular subgraph in bipartite (A, B) via max-flow."""
    # Filter to vertices of B with degree >= k
    cand_b = [j for j, m in enumerate(adj_masks) if m.bit_count() >= k]
    if len(cand_b) < k:
        return False
    for r in range(k, min(a, len(cand_b)) + 1):
        for a_sub in combinations(range(a), r):
            a_mask = 0
            for x in a_sub:
                a_mask |= 1 << x
            elig_b = [j for j in cand_b if (adj_masks[j] & a_mask).bit_count() >= k]
            if len(elig_b) < r:
                continue
            for b_sub in combinations(elig_b, r):
                if has_k_factor_flow(a_sub, b_sub, adj_masks, k):
                    return True
    return False


# ---------------------------------------------------------------------------
# Independent Tutte parity-refined (*) checker vs direct 2-factor solver
# ---------------------------------------------------------------------------
def has_tutte_obstruction(n, mult, tighten_shift=0):
    """Check directly over ALL disjoint (S, T) subsets whether (*) holds:
       2 e_L(T) + sum_C (e_L(C, T) - 1_{odd}) <= 2(|T| - |S| - 1 - tighten_shift).
    """
    # Represent edges as adjacency lists with multiplicities
    adj = [{} for _ in range(n)]
    for (u, v), m in mult.items():
        if m > 0:
            adj[u][v] = m
            adj[v][u] = m

    # Enumerate all 3^n assignments: 0 -> R, 1 -> S, 2 -> T
    for code in range(3 ** n):
        s_set = set()
        t_set = set()
        r_set = set()
        tmp = code
        for v in range(n):
            rem = tmp % 3
            tmp //= 3
            if rem == 1:
                s_set.add(v)
            elif rem == 2:
                t_set.add(v)
            else:
                r_set.add(v)
        if len(t_set) <= len(s_set):
            continue
        # e_L(T)
        e_t = 0
        for u in t_set:
            for v, m in adj[u].items():
                if v in t_set and u < v:
                    e_t += m
        # Components of L[R]
        seen = set()
        sum_comp = 0
        for start in r_set:
            if start in seen:
                continue
            comp = []
            q = deque([start])
            seen.add(start)
            while q:
                u = q.popleft()
                comp.append(u)
                for v in adj[u]:
                    if v in r_set and v not in seen:
                        seen.add(v)
                        q.append(v)
            e_ct = 0
            for u in comp:
                for v, m in adj[u].items():
                    if v in t_set:
                        e_ct += m
            sum_comp += e_ct - (e_ct % 2)
        lhs = 2 * e_t + sum_comp
        rhs = 2 * (len(t_set) - len(s_set) - 1 - tighten_shift)
        if lhs <= rhs:
            return True
    return False


def has_2_factor_cycle_decomp(n, mult):
    """Independent 2-factor solver via decomposing into vertex-disjoint 2-cycles & simple cycles."""
    # Precompute all valid cycles (length 2 if m_e >= 2, length >= 3 simple cycles)
    adj = [{} for _ in range(n)]
    for (u, v), m in mult.items():
        if m > 0:
            adj[u][v] = m
            adj[v][u] = m

    valid_masks = set()
    # Length-2 cycles (doubled edges)
    for (u, v), m in mult.items():
        if m >= 2:
            valid_masks.add((1 << u) | (1 << v))

    # Simple cycles of length >= 3 via DFS starting from min vertex of cycle
    for start in range(n):
        def dfs(cur, mask, length):
            for nxt in adj[cur]:
                if nxt == start and length >= 3:
                    valid_masks.add(mask)
                elif nxt > start and not ((mask >> nxt) & 1):
                    dfs(nxt, mask | (1 << nxt), length + 1)
        dfs(start, 1 << start, 1)

    # Exact set-partition DP over 2^n vertex subsets
    full = (1 << n) - 1
    dp = [False] * (1 << n)
    dp[0] = True
    cycle_list = sorted(valid_masks)
    for mask in range(1, 1 << n):
        # Pick lowest set bit of mask to avoid redundant splits
        low_bit = mask & -mask
        for cm in cycle_list:
            if (cm & low_bit) and ((cm & mask) == cm):
                if dp[mask ^ cm]:
                    dp[mask] = True
                    break
    return dp[full]


def ex_k_plus_1_formula(k, b):
    best = -1
    for n0 in range(0, min(b, k - 1) + 1):
        val = min(b + n0, k * (k - 1) - (2 * k - 3) * n0 + n0 * n0)
        if val > best:
            best = val
    return (k - 1) * b + best


def main():
    t0 = time.time()
    rec = Recorder()

    # ------------------------------------------------------------------
    # INDEPENDENT METHOD 1: Complete 2^(a*b) brute-force enumeration
    # for K_{a,b} against Theorem 1(4) & Theorem 2!
    # ------------------------------------------------------------------
    bf_ok = True
    # Enumerate ALL non-decreasing b-tuples of row bitmasks in [0, 2^a - 1]
    # (equivalent to enumerating all 2^(a*b) bipartite graphs up to B-permutation!)
    def exact_ex_bruteforce(a, b, k):
        best_e = 0
        max_mask = (1 << a) - 1
        # Generate non-decreasing tuples of length b from 0..max_mask
        def gen(idx, lo, cur, edge_sum):
            nonlocal best_e
            if idx == b:
                if edge_sum > best_e:
                    if not has_k_regular_flow(a, cur, k):
                        best_e = edge_sum
                return
            # Upper bound prune: remaining slots can add at most a edges each
            if edge_sum + (b - idx) * a <= best_e:
                return
            for m in range(max_mask, lo - 1, -1):
                cur.append(m)
                gen(idx + 1, m, cur, edge_sum + m.bit_count())
                cur.pop()
        gen(0, 0, [], 0)
        return best_e

    bf_details = []
    # Check k=2 (forests: ex = a + b - 1)
    for a, b in [(2, 2), (2, 3), (3, 3), (3, 4)]:
        got = exact_ex_bruteforce(a, b, 2)
        exp = a + b - 1
        if got != exp:
            bf_ok = False
        bf_details.append(f"K{a},{b}(k=2):{got}")

    # Check a = k = 3, b = 1..5
    for b in range(1, 6):
        got = exact_ex_bruteforce(3, b, 3)
        exp = 3 * b if b <= 2 else 2 * (b + 1)
        if got != exp:
            bf_ok = False
        bf_details.append(f"K3,{b}(k=3):{got}")

    # Check a = k+1 = 4, b = 1..5
    for b in range(1, 6):
        got = exact_ex_bruteforce(4, b, 3)
        exp = ex_k_plus_1_formula(3, b)
        if got != exp:
            bf_ok = False
        bf_details.append(f"K4,{b}(k=3):{got}")

    rec.check(
        "Independent 1: full brute-force + Edmonds-Karp max-flow matches Theorems 1(4) & 2",
        bf_ok,
        ", ".join(bf_details[:6]) + ", ...",
    )

    # ------------------------------------------------------------------
    # INDEPENDENT METHOD 2: Tutte parity-refined (*) vs cycle-DP 2-factor solver
    # on 120 random multigraphs (N = 4, 5, 6)
    # ------------------------------------------------------------------
    rng = random.Random(1822026)
    tutte_agree = True
    no_2f_cnt = 0
    has_2f_cnt = 0
    for n in [4, 5, 6]:
        pairs = list(combinations(range(n), 2))
        for _ in range(40):
            # Vary edge density so we get a healthy mix of 2-factor and no-2-factor instances
            p_edge = rng.uniform(0.25, 0.75)
            mult = {}
            for e in pairs:
                if rng.random() < p_edge:
                    mult[e] = rng.choice([1, 2, 3])
            has_2f = has_2_factor_cycle_decomp(n, mult)
            has_obs = has_tutte_obstruction(n, mult, tighten_shift=0)
            if has_2f == has_obs:
                tutte_agree = False
            if has_2f:
                has_2f_cnt += 1
            else:
                no_2f_cnt += 1
    rec.check(
        "Independent 2: Tutte parity-refined (*) agrees 100% with cycle-DP 2-factor solver",
        tutte_agree and no_2f_cnt >= 20 and has_2f_cnt >= 20,
        f"120 multigraphs: {has_2f_cnt} with 2-factor, {no_2f_cnt} without",
    )

    # Independent Negative Control 1: Tightening (*) by -1 fails on K_4 U K_1 and K_{2,3}
    m_star5 = {(u, v): 2 for u, v in combinations(range(1, 5), 2)}
    m_k23 = {(u, v): 2 for u in [0, 1] for v in [2, 3, 4]}
    neg1_ok = (
        has_tutte_obstruction(5, m_star5, tighten_shift=0)
        and not has_tutte_obstruction(5, m_star5, tighten_shift=1)
        and has_tutte_obstruction(5, m_k23, tighten_shift=0)
        and not has_tutte_obstruction(5, m_k23, tighten_shift=1)
    )
    rec.check("Independent negative control 1: tightening (*) by 2 fails on K_4 U K_1 and K_{2,3}", neg1_ok)

    # ------------------------------------------------------------------
    # INDEPENDENT METHOD 3: Exhaustive Regime 2 & 3 check at a=5, k=3
    # Verify EVERY R_3-free graph on K_{5,*} with f + sum n_u >= 1 has W_3 < 12!
    # ------------------------------------------------------------------
    # Profiles (f, n0 >= n1 >= n2 >= n3 >= n4) satisfying (C1): f + n0 + n1 <= 2 and f + sum n_u >= 1
    profiles = []
    for f in range(0, 3):
        for n0 in range(0, 3 - f):
            for n1 in range(0, min(n0, 2 - f - n0) + 1):
                for n2 in range(0, n1 + 1):
                    for n3 in range(0, n2 + 1):
                        for n4 in range(0, n3 + 1):
                            if f + n0 + n1 + n2 + n3 + n4 >= 1:
                                profiles.append((f, (n0, n1, n2, n3, n4)))

    pairs5 = list(combinations(range(5), 2))
    reg23_strict_ok = True
    max_reg23_w = 0
    for f, ns in profiles:
        # Allowed edges e=(u,v) must satisfy m_e <= 2 - f - n_u - n_v
        caps = [max(0, 2 - f - ns[u] - ns[v]) for (u, v) in pairs5]
        # Base weight from full and deg-4 vertices
        base_w = 3 * f + 2 * sum(ns)
        # Check if even sum(caps) + base_w < 12 (instant prune!)
        if base_w + sum(caps) < 12:
            if base_w + sum(caps) > max_reg23_w:
                max_reg23_w = base_w + sum(caps)
            continue
        # Otherwise test ALL multigraphs M <= caps satisfying (C2) with base_w + sum(m_e) >= 12
        # Build base adj_masks for full + deg-4 vertices
        base_masks = [0b11111] * f
        for u, cnt in enumerate(ns):
            base_masks.extend([0b11111 ^ (1 << u)] * cnt)

        # Backtrack over pair multiplicities m_e in 0..caps[i]
        m_cur = [0] * 10

        def search_m(idx, cur_sum):
            nonlocal reg23_strict_ok, max_reg23_w
            if base_w + cur_sum + sum(caps[idx:]) < 12:
                return
            if idx == 10:
                # Check (C2) at all 5 vertices
                for u in range(5):
                    cnt_act = 0
                    for x in range(5):
                        if x == u:
                            continue
                        e_idx = pairs5.index((min(u, x), max(u, x)))
                        if ns[x] + m_cur[e_idx] >= 1:
                            cnt_act += 1
                    if f + ns[u] + cnt_act > 3:
                        return
                # Build full bipartite graph and check with Edmonds-Karp flow detector!
                masks = base_masks[:]
                for i, (u, v) in enumerate(pairs5):
                    if m_cur[i] > 0:
                        pm = 0b11111 ^ (1 << u) ^ (1 << v)
                        masks.extend([pm] * m_cur[i])
                if not has_k_regular_flow(5, masks, 3):
                    reg23_strict_ok = False
                    if base_w + cur_sum > max_reg23_w:
                        max_reg23_w = base_w + cur_sum
                return
            for mv in range(caps[idx], -1, -1):
                m_cur[idx] = mv
                search_m(idx + 1, cur_sum + mv)

        search_m(0, 0)

    rec.check(
        "Independent 3: exhaustive Regime 2 & 3 check at a=5, k=3 confirms W_3 < 12 whenever f + sum n_u >= 1",
        reg23_strict_ok,
        f"profiles={len(profiles)}, all_strictly_below_12={reg23_strict_ok}",
    )

    # Independent Negative Control 2: Dropping (C3) at k=3, p=1 allows f=0, n_0=1, H-{0}=C_4 + {0,1},{0,2}
    # (weight 12), which satisfies (C1) & (C2) yet DOES contain a 3-regular subgraph!
    # C_4 on {1,2,3,4}: (1,2),(2,3),(3,4),(4,1) with mult 2, plus (0,1),(0,2) with mult 1, plus n_0=1
    neg2_masks = [0b11111 ^ (1 << 0)]  # n_0 = 1 (weight 2)
    for (u, v), mult_val in [((1, 2), 2), ((2, 3), 2), ((3, 4), 2), ((1, 4), 2), ((0, 1), 1), ((0, 2), 1)]:
        neg2_masks.extend([0b11111 ^ (1 << u) ^ (1 << v)] * mult_val)
    neg2_weight = sum(m.bit_count() - 2 for m in neg2_masks)
    neg2_has_r3 = has_k_regular_flow(5, neg2_masks, 3)
    rec.check(
        "Independent negative control 2: (C1)+(C2) without (C3) hits W_3=12 at p=1, caught by flow solver",
        neg2_weight == 12 and neg2_has_r3,
        f"W_3={neg2_weight}, contains_R3={neg2_has_r3}",
    )

    # Independent Negative Control 3: Sharpness of Lemma 4.2 at k=3 (4 edges) and k=5 (28 edges)
    # k=3: P_3 with mult 2 on {0,1,2}: edges (0,1):2, (1,2):2 => 4 edges, no 2-factor
    l_k3 = {(0, 1): 2, (1, 2): 2}
    # k=5: S={0,1}, T={2,3,4}: K_2 on S + K_{2,3} between S and T, mult 4 => 7*4 = 28 edges, no 2-factor
    l_k5 = {(0, 1): 4}
    for u in [0, 1]:
        for v in [2, 3, 4]:
            l_k5[(u, v)] = 4
    sharp_lem42 = (
        sum(l_k3.values()) == 4
        and not has_2_factor_cycle_decomp(3, l_k3)
        and sum(l_k5.values()) == 28
        and not has_2_factor_cycle_decomp(5, l_k5)
    )
    rec.check(
        "Independent negative control 3: Lemma 4.2 is sharp at k=3 (e=4) and k=5 (e=28)",
        sharp_lem42,
    )

    elapsed = time.time() - t0
    print(f"\nSummary: {rec.passed} passed, {rec.failed} failed in {elapsed:.2f}s")
    if rec.failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
