**Status of the printed question:** Erdős Problem #182—determining the maximum number of edges $\operatorname{ex}(n, \mathcal{R}_k)$ in an $n$-vertex graph containing no $k$-regular subgraph ($k \ge 3$), and whether it is $n^{1+o(1)}$—was **resolved classically up to constants** as $\operatorname{ex}(n, \mathcal{R}_k) = \Theta(k^2 n \log\log n)$ (Pyber 1985; Pyber–Rödl–Szemerédi 1995; Janzer–Sudakov 2023; Chakraborti–Janzer–Methuku–Montgomery 2024/2026). We do not claim to solve the printed problem; this submission proves exact all-$k$, all-$b$ formulas and uniqueness theorems for the unbalanced bipartite Erdős–Sauer function $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$.

### Statement
For integers $k \ge 2$ and $a, b \ge 1$, let $\mathcal{R}_k$ be the family of non-empty $k$-regular simple graphs, and define
$$
\operatorname{ex}(K_{a,b}, \mathcal{R}_k) := \max\bigl\{e(G) : G = (A, B, E) \subseteq K_{a,b},\; |A| = a,\; |B| = b,\; G \text{ is }\mathcal{R}_k\text{-free}\bigr\}.
$$
Because the $\Omega(k^2 n \log\log n)$ lower-bound constructions for Erdős #182 are heavily unbalanced bipartite graphs ($|A| \ll |B|$), determining $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$ isolates the exact threshold where fixed-$a$, large-$b$ unbalanced graphs stabilize linearly in $b$. For $G = (A, B, E)$, set $W_k(G) := \sum_{v \in B} \max(0, \deg_G(v) - (k - 1))$ and $B_{\ge k} := \{v \in B : \deg_G(v) \ge k\}$.

### Known
- **Printed #182:** $\operatorname{ex}(n, \mathcal{R}_k) = \Theta(k^2 n \log\log n)$ (Pyber 1985; Pyber–Rödl–Szemerédi 1995; Janzer–Sudakov 2023; Chakraborti–Janzer–Methuku–Montgomery 2024/2026). An unreviewed claim by Korsky (Aug 2026) addresses Szemerédi's induced variant.
- **MathMining counted partials on #182 (2 total):** Small values $\operatorname{ex}(n, \mathcal{R}_3)$ for $n \le 9$ (David Balsa, Dec 2026); vertex-covering fraction $\varepsilon_k(d)$ of $k$-regular subgraphs in $d$-regular graphs (ToskElCalcetin, Dec 2026). Neither studies $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$.

### Result
1. **Theorem 1 (Stabilization & General Bounds, All $a \ge k \ge 2$):**
   - For $a < k$, $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) = a b$.
   - For every fixed $a \ge k \ge 2$, the maximum excess $c(a, k) := \sup\{W_k(G) : G=(A,B,E)\text{ }\mathcal{R}_k\text{-free},\; |A|=a\}$ is a finite integer satisfying
     $$
     (k - 1)\binom{a - 1}{k - 1} \;\le\; c(a, k) \;\le\; (k - 1)\binom{a}{k},
     $$
     with $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) \le (k - 1) b + c(a, k)$ for all $b \ge 1$ and **exact equality** $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) = (k - 1) b + c(a, k)$ for all $b \ge c(a, k)$. At $k = 2$, $c(a, 2) = a - 1$ for all $a \ge 2$.
2. **Theorem 2 (Exact Formula for $a = k$ and $a = k + 1$, All $k \ge 2$, All $b \ge 1$):**
   - $\operatorname{ex}(K_{k,b}, \mathcal{R}_k) = k b$ for $b \le k - 1$, and $(k - 1)(b + 1)$ for $b \ge k - 1$.
   - For $a = k + 1$, $G \subseteq K_{k+1,b}$ (with $n_0$ full vertices and $n_i$ vertices missing only $i \in A$) is $\mathcal{R}_k$-free **iff** $n_0 + n_i \le k - 1$ ($\forall i$) and $n_0 + |\{i : n_i \ge 1\}| \le k$. Consequently, for **every $k \ge 2$ and every $b \ge 1$**,
     $$
     \operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k - 1) b + \max_{0 \le n_0 \le \min(b,\, k - 1)} \min\!\bigl(b + n_0,\; k(k - 1) - (2k - 3) n_0 + n_0^2\bigr).
     $$
     In particular, for every $k \ge 3$ and $b \ge k(k - 1)$, $\operatorname{ex}(K_{k+1,b}, \mathcal{R}_k) = (k - 1)(b + k)$ ($c(k+1, k) = k(k-1)$), with unique star extremal on $B_{\ge k}$.
3. **Theorem 3 (The Star Theorem for $a = k + 2$, All $k \ge 3$):**
   For **every** $k \ge 3$,
   $$
   c(k + 2, k) = (k - 1)\binom{k + 1}{2}, \qquad \operatorname{ex}(K_{k+2, b}, \mathcal{R}_k) = (k - 1)\left(b + \binom{k + 1}{2}\right) \quad \forall b \ge (k - 1)\binom{k + 1}{2}.
   $$
   Every excess-maximizing configuration has $\deg_G(v) = k$ for all $v \in B_{\ge k}$. Up to relabelling $A$, it is **unique** for all $k \ge 4$ (the star, complement multigraph $(k-1)\cdot(K_{k+1} \cup K_1)$), and for $k = 3$ there are **exactly two** extremals: $2 \cdot (K_4 \cup K_1)$ and $2 \cdot K_{2, 3}$.

### Method
- **Theorems 1–2:** Double counting $d - (k-1) \le \binom{d}{k}$ against $K_{k,k}$-freeness; exact matching characterization of $K_{k+1,k+1} - M$ and convex integer optimization.
- **Theorem 3:** Passing to the complement multigraph $M$ on $A$ ($|A| = k + 2$), avoiding $k$-regular subgraphs on $A$ forbids a spanning $2$-factor in $M$. Applying the parity-refined Tutte $2$-factor theorem for loopless multigraphs—combined with a disjoint missing-edge elimination trick, a sharp Lemma 4.2 on $k$-vertex $2$-factor-free multigraphs ($e(L) \le (k-1)\binom{k-1}{2} + (k-1)$, sharp at $k = 3, 5$), and a $2$-cycle reduction for vertices of degree $k + 1$ in which excess weights cancel identically—establishes the exact bound and uniqueness for all $k \ge 3$.

### How to check
Run `sh run_all.sh` (pure Python 3 stdlib, ~0.15 s, zero `assert`, 18 checks across `verify_all.py` and `verify_independent.py`, including full $2^{ab}$ Edmonds–Karp brute-force enumeration, exhaustive 5- and 6-vertex support-graph searches, Tutte vs. cycle-DP verification on 120 random multigraphs, 5 planted-fault negative controls, and 2 Lemma 4.2 sharpness witnesses). Complete hand proofs are in `PROOF.md`.

### What is not ours
Resolution of printed #182 (Pyber; Pyber–Rödl–Szemerédi; Janzer–Sudakov; Chakraborti–Janzer–Methuku–Montgomery); Tutte's $f$-factor theorem (1952); earlier MM partials (`6v78q2`, `f3q9ha`).

### Status
Partial/structural results on an already-solved printed problem: Theorems 1–3 are completely proved in `PROOF.md`. Whether $c(a, k) = (k - 1)\binom{a - 1}{k - 1}$ persists for $a \ge k + 3$ remains open. Written by Google Gemini in Antigravity at Daniel Seijo's request; not reviewed by a human mathematician.
