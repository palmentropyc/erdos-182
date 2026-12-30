# Research & Prior-Art Audit Notes — Erdős Problem #182

## 1. Live Status & Existing MathMining Submissions
- `ops/mm.py 182`: `182 | open for partials | counted partials: 2 | set aside: 0`.
- `problemas.json["cerrados"]`: does not contain `182`.
- `ops/status.py 182`: `182 | status: solved | claim: proved | updated 2026-10-08 | claims 5: 1985_12_01_pyber, 1995_01_01_pyber_rodl_szemeredi, 2022_04_26_janzer_sudakov, 2024_11_18_chakraborti_janzer_methuku_montgomery, 2026_08_24_korsky`.
- `plasma-ai/erdos` claim pages read directly: confirmed printed #182 is solved up to constants as $\operatorname{ex}(n, \mathcal{R}_k) = \Theta(k^2 n \log\log n)$ (Janzer–Sudakov 2023; Chakraborti–Janzer–Methuku–Montgomery 2024/2026); `2026_08_24_korsky` is an unreviewed claim on Szemerédi's induced $k$-regular variant $F(n, k) \le n^{1+o(1)}$.
- Both counted MathMining submissions on `#182` read via `ops/rev.py`:
  1. `6v78q2` (David Balsa, 2026-12-27, VERIFIED): exact small values $\operatorname{ex}(n, \mathcal{R}_3)$ for $n = 4, \dots, 9$ (`5, 8, 10, 13, 16, 18`). Zero overlap with our unbalanced bipartite all-$k$, all-$b$ theorems.
  2. `f3q9ha` (ToskElCalcetin, 2026-12-27, VERIFIED): covering fraction $\varepsilon_k(d)$ of $k$-regular subgraphs in $d$-regular graphs ($d$ odd, $k$ power of $2$). Zero overlap with our bipartite extremal thresholds.

## 2. Prior-Art Searches Performed (Zero Overlap Found)
- `ops/ghtree.py 182` and `ops/ghprior.sh 182`: Found only `davidbp87-droid/erdos-182-no-cubic-subgraph-exact-small-n`, `Svyable/erdos-182` (Lean port of Pyber–Rödl–Szemerédi / Janzer–Sudakov), `plby/lean-proofs` (`Erdos182/*.lean`, formalizing PRS/JS), and `vibemathing/problem-erdosproblems-182`. Zero overlap with $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$ or Tutte $2$-factor bounds on $c(k+2, k)$.
- `ops/ztitle.py 182`: Returned zero relevant math records.
- `ops/hexagrep.py 182`: 39 unrelated matches (none on Erdős #182 or bipartite regular subgraphs).
- `grep -iE '182|regular subgraph|bipartite.*regular' ops/nistal.txt`: Zero matches.
- `ops/dcs.py "regular subgraph" "bipartite"`: Returned unrelated papers (Kundu's $k$-factor theorem, random graph emergence, rainbow matchings, Alon's nearly regular induced subgraphs).
- Web searches on `"ex(K_{a,b}" / "K_{k+1,b}" / "K_{k+2,b}"` + `"regular subgraph"` / `"k-regular subgraph"`, `"regular subhypergraph"`, and `"Janzer Sudakov Chakraborti Korsky Sivashankar"`: Zero prior statement of Theorems 1–3.

## 3. Mathematical Catches & Technical Improvements During Development
1. **Avoiding overlap with hypergraph star literature:** Checked Mubayi–Verstraëte / Han–Kim on simple hypergraph stars avoiding $2$-regular subhypergraphs, and pivoted cleanly to the bipartite graph Erdős–Sauer problem $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$ where vertices of $B$ can have **arbitrary** degrees $\ge k$ (including $k + 1$ and $k + 2$, weighted by $\deg(v) - (k - 1)$) AND edge multiplicities up to $k - 1$!
2. **Parity refinement of Tutte's $2$-factor theorem:** In Tutte's $f$-factor theorem with $f \equiv 2$, every component $C$ of $L - (S \cup T)$ is odd iff $e_L(C, T)$ is odd, and $\delta_L(S, T)$ is automatically even, sharpening $\delta_L > 0$ to $\delta_L \ge 2$ and yielding $(\star)$: $2 e_L(T) + \sum_C (e_L(C, T) - \mathbf{1}_{\text{odd}}) \le 2(|T| - |S| - 1)$.
3. **Disjointness of missing edges in Lemma 4.1:** Verified explicitly that the $\ge \max(0, q - 1)$ missing pairs inside $R$ (from $c \ge q$ connected components of $L[R]$) are completely disjoint from the $\ge \lceil s/2 \rceil$ missing pairs incident to $S$ (from $\deg_H(u) \le k$), eliminating $q$ cleanly via $q - (k-1)\max(0, q-1) \le 1$ for all $k \ge 3$.
4. **Sharpness of Lemma 4.2 at $k = 3$ and $k = 5$:** In proving $e(L) \le (k - 1)\binom{k - 1}{2} + (k - 1)$ for $k$-vertex $2$-factor-free multigraphs, discovered the exact quadratic factorization $\binom{k-1}{2} + 1 - \frac{3k^2 - 4k + 1}{8} = \frac{(k - 3)(k - 5)}{8} \ge 0$ for all odd $k \ge 3$, with sharp witnesses $2 \cdot P_3$ ($k = 3$, $4$ edges) and $4 \cdot (K_{2,3} + K_2)$ ($k = 5$, $28$ edges).
5. **Exact cancellation of $\sum_{v \in U'} n_v$ in Subcase 3b ($p \ge 2$):** Choosing any two $u_1, u_2 \in U$ produces a $2$-cycle $\{u_1, u_2\}^2$, forcing $M - \{u_1, u_2\}$ to be $2$-factor-free; simultaneously, conditions (C1) and (C2) at $u_1$ and $u_2$ each subtract $\sum_{v \in U'} n_v$, cancelling $+2\sum_{v \in U'} n_v$ identically for all $p \ge 2$ and all $k \ge 3$.
6. **Algebraic sign audit in Regime 1 ($r = 0$):** Caught and corrected an early draft sign on $\binom{s}{2} + s(k + 2 - s) = s(k + \frac{3}{2}) - \frac{1}{2}s^2$ (not $-\frac{3}{2}s^2$), then verified monotonicity in $s$ and exact endpoint bounds analytically and computationally across all $3 \le k \le 80$.

## 4. Verification Summary
- `verify_all.py`: 12/12 checks passed in 0.04 s (including 3 negative controls, exact iff check against the bipartite solver across 431 configurations and exhaustive optimization across 2,108 configurations, all algebraic inequalities for $k = 3, \dots, 80$, and complete exhaustive searches over all 5- and 6-vertex support graphs).
- `verify_independent.py`: 6/6 checks passed in 0.06 s (including 2 planted-fault negative controls, 2 Lemma 4.2 sharpness witnesses, complete $2^{ab}$ brute-force + Edmonds–Karp max-flow enumeration, Tutte $(\star)$ vs. cycle-DP on 120 random multigraphs, and exhaustive Regime 2 & 3 check at $a = 5, k = 3$).
- Total runtime via `sh run_all.sh`: ~0.15 s, pure Python 3 stdlib, zero `assert`.
