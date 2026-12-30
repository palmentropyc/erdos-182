# Exact Bipartite Erdős–Sauer Thresholds $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$ via Tutte $2$-Factor Theory (Erdős Problem #182)

> **Status of the printed problem:** The printed question of Erdős Problem #182—determining the maximum number of edges $\operatorname{ex}(n, \mathcal{R}_k)$ in an $n$-vertex graph containing no $k$-regular subgraph ($k \ge 3$), and whether it is $n^{1+o(1)}$—was **resolved classically up to constants** as $\operatorname{ex}(n, \mathcal{R}_k) = \Theta(k^2 n \log\log n)$ (Pyber 1985 for $O(k^2 n \log n)$; Pyber–Rödl–Szemerédi 1995 for $\Omega(n \log\log n)$; Janzer–Sudakov 2023 for $O_k(n \log\log n)$; Chakraborti–Janzer–Methuku–Montgomery 2024/2026 for $\Theta(k^2 n \log\log n)$). We do **not** claim to solve the printed problem; this document establishes exact all-$k$, all-$b$ extremal formulas and uniqueness theorems for the unbalanced bipartite Erdős–Sauer function $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$.

---

## 1. Setup, Motivation, and Main Results

For an integer $k \ge 2$, let $\mathcal{R}_k$ denote the family of all non-empty $k$-regular simple graphs. A simple graph $G$ is **$\mathcal{R}_k$-free** if it contains no $k$-regular subgraph. For integers $a, b \ge 1$, define the **bipartite Erdős–Sauer function**
$$
\operatorname{ex}(K_{a,b}, \mathcal{R}_k) := \max\bigl\{e(G) : G = (A, B, E) \subseteq K_{a,b},\; |A| = a,\; |B| = b,\; G \text{ is } \mathcal{R}_k\text{-free}\bigr\}.
$$
Motivation from Erdős #182: the Pyber–Rödl–Szemerédi (1995) and Chakraborti–Janzer–Methuku–Montgomery (2024/2026) lower-bound constructions achieving $\Omega(k^2 n \log\log n)$ edges with no $k$-regular subgraph are **heavily unbalanced bipartite graphs** $G = (A, B, E)$ with $|A| \ll |B|$. Determining $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$ precisely characterizes the fixed-$a$, large-$b$ unbalanced regime where the edge density stabilizes linearly in $b$.

For any bipartite graph $G = (A, B, E)$ with $|A| = a$, define the **excess weight** above $(k - 1)$ per vertex of $B$:
$$
W_k(G) := \sum_{v \in B} \max\!\bigl(0,\; \deg_G(v) - (k - 1)\bigr),
$$
and let $B_{\ge k} := \{v \in B : \deg_G(v) \ge k\}$. Note that $e(G) \le (k - 1)|B| + W_k(G)$, with equality whenever every vertex in $B \setminus B_{\ge k}$ has degree $k - 1$.

### Theorem 1 (Stabilization and General Bounds for All $a \ge k \ge 2$)
1. For $1 \le a < k$ and every $b \ge 1$, $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) = a b$.
2. For every fixed $a \ge k \ge 2$, the supremum
   $$
   c(a, k) := \sup\bigl\{W_k(G) : G = (A, B, E) \text{ is bipartite and } \mathcal{R}_k\text{-free with } |A| = a\bigr\}
   $$
   is a finite integer satisfying the universal bounds
   $$
   (k - 1)\binom{a - 1}{k - 1} \;\le\; c(a, k) \;\le\; (k - 1)\binom{a}{k}.
   $$
3. For every $b \ge 1$, $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) \le (k - 1) b + c(a, k)$, with **exact equality**
   $$
   \operatorname{ex}(K_{a,b}, \mathcal{R}_k) = (k - 1) b + c(a, k)
   $$
   for all $b \ge c(a, k)$ (in fact for all $b \ge b_0(a, k)$, where $b_0(a, k) \le c(a, k)$ is the minimum of $|B_{\ge k}|$ among excess-maximizing graphs).
4. At $k = 2$, the star lower bound is exact for all $a \ge 2$: $c(a, 2) = a - 1$, and $\operatorname{ex}(K_{a,b}, \mathcal{R}_2) = a + b - 1$ for all $a, b \ge 1$.

### Theorem 2 (Exact Formula and Structural Characterization for $a = k$ and $a = k + 1$, All $k \ge 2$, All $b \ge 1$)
1. For $a = k \ge 2$ and every $b \ge 1$:
   $$
   \operatorname{ex}(K_{k,b}, \mathcal{R}_k) = \begin{cases} k b & \text{if } 1 \le b \le k - 1, \\ (k - 1)(b + 1) & \text{if } b \ge k - 1. \end{cases}
   $$
   In particular, $c(k, k) = k - 1 = (k - 1)\binom{k - 1}{k - 1}$.
2. For $a = k + 1$ ($k \ge 2$), let $n_0$ be the number of full vertices ($\deg_G(v) = k + 1$) in $B$, and for each $i \in A$ let $n_i$ be the number of vertices in $B$ with $N_G(v) = A \setminus \{i\}$. Then $G \subseteq K_{k+1, b}$ is $\mathcal{R}_k$-free **if and only if**:
   $$
   n_0 + n_i \le k - 1 \quad (\forall i \in A) \qquad \text{and} \qquad n_0 + \bigl|\{i \in A : n_i \ge 1\}\bigr| \le k.
   $$
3. Consequently, for **every $k \ge 2$ and every $b \ge 1$**:
   $$
   \operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k - 1) b + \max_{0 \le n_0 \le \min(b,\, k - 1)} \min\!\bigl(b + n_0,\; k(k - 1) - (2k - 3) n_0 + n_0^2\bigr).
   $$
   In particular, for every $k \ge 3$:
   - $\operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k + 1) b$ for $1 \le b \le k - 1$;
   - $\operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k - 1)(b + k)$ for every $b \ge k(k - 1)$, so $c(k + 1, k) = k(k - 1) = (k - 1)\binom{k}{k - 1}$;
   - the excess-maximizing configuration on $B_{\ge k}$ is **unique up to relabelling $A$**: $n_0 = 0$, $k$ distinct types of degree $k$ each of multiplicity $k - 1$, and one vertex of $A$ contained in all $k(k - 1)$ neighborhoods (the **star**).

### Theorem 3 (The Star Theorem for $a = k + 2$ — Exact Value and Uniqueness for All $k \ge 3$)
For **every** integer $k \ge 3$:
$$
c(k + 2, k) = (k - 1)\binom{k + 1}{2} = \frac{(k - 1) k (k + 1)}{2}.
$$
Hence, for every $k \ge 3$ and every $b \ge (k - 1)\binom{k + 1}{2}$,
$$
\operatorname{ex}(K_{k+2, b}, \mathcal{R}_k) = (k - 1)\left(b + \binom{k + 1}{2}\right).
$$
Furthermore, every $\mathcal{R}_k$-free bipartite graph $G = (A, B, E)$ with $|A| = k + 2$ attaining $W_k(G) = (k - 1)\binom{k + 1}{2}$ has $\deg_G(v) = k$ for every $v \in B_{\ge k}$, and up to relabelling $A$:
- for every $k \ge 4$, the neighborhood multiset $\{N_G(v) : v \in B_{\ge k}\}$ is **unique**: the **star** configuration consisting of $k - 1$ copies of every $k$-subset of $A$ containing a fixed apex $v_0 \in A$ (complement multigraph $\{A \setminus N_G(v) : v \in B_{\ge k}\} = (k - 1) \cdot (K_{k+1} \cup K_1)$);
- for $k = 3$, there are **exactly two** extremal configurations on $B_{\ge 3}$: the star ($2 \cdot (K_4 \cup K_1)$ in complement) and the complete bipartite complement ($2 \cdot K_{2, 3}$).

---

## 2. Proof of Theorem 1

1. **Case $a < k$:** Every $v \in B$ has $\deg_G(v) \le |A| = a < k$, so no vertex of $B$ can lie in a $k$-regular subgraph. Since any non-empty bipartite $k$-regular subgraph must intersect $B$, $K_{a,b}$ itself is $\mathcal{R}_k$-free, giving $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) = a b$.

2. **Lower bound (the star construction):** Fix an apex $v_0 \in A$. Form $B_{\ge k}$ by placing $k - 1$ vertices for each of the $\binom{a - 1}{k - 1}$ subsets $S \in \binom{A}{k}$ satisfying $v_0 \in S$, each adjacent to $S$. Suppose for contradiction that this bipartite graph contains a $k$-regular subgraph $H$ on $A' \sqcup B'$. Since $H$ is $k$-regular bipartite, $|A'| = |B'| \ge k$, and every $v \in B'$ has $\deg_G(v) = k$, so $N_H(v) = N_G(v)$ and hence $v_0 \in N_H(v)$ for every $v \in B'$. Thus $\deg_H(v_0) = |B'|$. Since $H$ is $k$-regular, $|B'| = k$, forcing $|A'| = k$ as well. Hence $N_G(v) = A'$ for all $k$ vertices $v \in B'$, contradicting the fact that every $k$-subset $S$ has multiplicity $k - 1$. Therefore the star graph is $\mathcal{R}_k$-free and has excess weight $W_k = (k - 1)\binom{a - 1}{k - 1}$, proving $c(a, k) \ge (k - 1)\binom{a - 1}{k - 1}$.

3. **Upper bound (double counting):** First observe that $d - (k - 1) \le \binom{d}{k}$ for every integer $d \ge k \ge 2$: equality holds at $d = k$, and advancing $d \to d + 1$ increases the left side by $1$ and the right side by $\binom{d}{k - 1} \ge \binom{k}{k - 1} = k \ge 1$. Now let $G = (A, B, E)$ be any $\mathcal{R}_k$-free bipartite graph with $|A| = a$. Every $k$-subset $S \in \binom{A}{k}$ is contained in $N_G(v)$ for at most $k - 1$ vertices $v \in B$ (otherwise $S$ and $k$ such vertices form a $K_{k, k} \in \mathcal{R}_k$). Therefore
   $$
   W_k(G) = \sum_{v \in B_{\ge k}} \bigl(\deg_G(v) - (k - 1)\bigr) \le \sum_{v \in B_{\ge k}} \binom{\deg_G(v)}{k} = \sum_{S \in \binom{A}{k}} \bigl|\{v \in B : S \subseteq N_G(v)\}\bigr| \le (k - 1)\binom{a}{k}.
   $$
   Hence $c(a, k)$ is a finite integer satisfying $c(a, k) \le (k - 1)\binom{a}{k}$.

4. **Stabilization:** For any $\mathcal{R}_k$-free $G \subseteq K_{a, b}$,
   $$
   e(G) = \sum_{v \in B} \deg_G(v) \le \sum_{v \in B} (k - 1) + \sum_{v \in B_{\ge k}} \bigl(\deg_G(v) - (k - 1)\bigr) = (k - 1) b + W_k(G) \le (k - 1) b + c(a, k).
   $$
   Conversely, let $G^*$ be an $\mathcal{R}_k$-free bipartite graph on $(A, B^*)$ attaining $W_k(G^*) = c(a, k)$ with $B^* = B^*_{\ge k}$ of minimum size $b_0(a, k)$. Since each vertex of $B^*_{\ge k}$ contributes at least $1$ to $W_k(G^*)$, we have $b_0(a, k) \le c(a, k)$. For any $b \ge b_0(a, k)$, adding $b - b_0(a, k)$ vertices to $B^*$ each connected to any $k - 1$ vertices of $A$ adds no vertex of degree $\ge k$ in $B$, so no new vertex can lie in any $k$-regular subgraph. The resulting graph in $K_{a, b}$ is $\mathcal{R}_k$-free and has $(k - 1) b + c(a, k)$ edges.

5. **Case $k = 2$:** A graph is $\mathcal{R}_2$-free if and only if it is acyclic (a forest). Every forest on $a + b$ vertices has at most $a + b - 1$ edges, achieved by a spanning tree of $K_{a, b}$ (e.g., one vertex of $A$ adjacent to all of $B$ and one vertex of $B$ adjacent to all of $A$). Thus $\operatorname{ex}(K_{a, b}, \mathcal{R}_2) = a + b - 1 = (2 - 1) b + (a - 1)$, giving $c(a, 2) = a - 1$. $\square$

---

## 3. Proof of Theorem 2

### Part 1: $a = k$
In $G \subseteq K_{k, b}$, a $k$-regular subgraph must use all $k$ vertices of $A$ and $k$ vertices of $B$ each of degree $k$ (a copy of $K_{k, k}$). Thus $G$ is $\mathcal{R}_k$-free if and only if at most $k - 1$ vertices of $B$ have degree $k$. If $b \le k - 1$, $K_{k, b}$ itself is $\mathcal{R}_k$-free and has $k b$ edges. If $b \ge k - 1$, at most $k - 1$ vertices of $B$ have degree $k$ and the remaining $b - (k - 1)$ have degree $\le k - 1$, giving $e(G) \le (k - 1) k + (b - k + 1)(k - 1) = (k - 1)(b + 1)$, achieved with equality.

### Part 2: Structural characterization for $a = k + 1$
Let $G = (A, B, E) \subseteq K_{k+1, b}$, with $n_0$ vertices of degree $k + 1$ (full) and $n_i$ vertices with $N_G(v) = A \setminus \{i\}$ (type $i$) for each $i \in A$. Set $s := |\{i \in A : n_i \ge 1\}|$.

- **Necessity:** Suppose $G$ is $\mathcal{R}_k$-free.
  1. For any $i \in A$, every full vertex and every type-$i$ vertex is adjacent to all $k$ vertices of $A \setminus \{i\}$. If $n_0 + n_i \ge k$, choosing $k$ such vertices yields $K_{k, k} \subseteq G$, contradiction. Thus $n_0 + n_i \le k - 1$.
  2. If $n_0 + s \ge k + 1$, choose $s' := \min(k + 1, s)$ distinct active types $i_1, \dots, i_{s'}$ (picking one vertex $v_r$ of type $i_r$) and $k + 1 - s' \le n_0$ full vertices $v_{s'+1}, \dots, v_{k+1}$. Pair the remaining $k + 1 - s'$ vertices of $A \setminus \{i_1, \dots, i_{s'}\}$ bijectively with $v_{s'+1}, \dots, v_{k+1}$, and delete each paired edge from the complete bipartite graph between $A$ and $\{v_1, \dots, v_{k+1}\}$. This produces a $k$-regular subgraph $K_{k+1, k+1} - M \subseteq G$, contradiction. Thus $n_0 + s \le k$.
- **Sufficiency:** Suppose $n_0 + n_i \le k - 1$ ($\forall i \in A$) and $n_0 + s \le k$, and suppose for contradiction that $H \subseteq G$ is a $k$-regular subgraph on $A' \sqcup B'$. Then $|A'| = |B'| \in \{k, k + 1\}$ and $B' \subseteq B_{\ge k}$.
  - If $|A'| = k$, say $A' = A \setminus \{i\}$, every $v \in B'$ must be adjacent to all of $A \setminus \{i\}$, hence is full or of type $i$, forcing $n_0 + n_i \ge |B'| = k$, contradiction.
  - If $|A'| = k + 1$, then $|B'| = k + 1$. Each $v \in B'$ has $\deg_H(v) = k$ and each $i \in A$ has $\deg_H(i) = k$, so the non-edges of $H$ between $A$ and $B'$ form a perfect matching. In particular, no two vertices of $B'$ can have the same type $i$ (both would be non-adjacent to $i$ in $H$, forcing $\deg_H(i) \le k - 1$). Therefore $|B'| \le n_0 + s \le k < k + 1$, contradiction.

### Part 3: Exact maximization for $a = k + 1$
For any $\mathcal{R}_k$-free $G \subseteq K_{k+1, b}$, $e(G) \le (k - 1) b + 2 n_0 + \sum_{i \in A} n_i$. Fix $n_0 \in \{0, 1, \dots, \min(b, k - 1)\}$. The constraints on $(n_i)_{i \in A}$ are: $0 \le n_i \le k - 1 - n_0$, at most $s \le k - n_0$ indices have $n_i \ge 1$, and $\sum_{i \in A} n_i \le b - n_0$. Hence the maximum of $\sum_{i \in A} n_i$ for fixed $n_0$ is exactly $\min\bigl(b - n_0,\; (k - n_0)(k - 1 - n_0)\bigr)$, which is always realizable (fill active types greedily up to $k - 1 - n_0$ each, and set the remaining $b - n_0 - \sum n_i$ vertices of $B$ to degree $k - 1$). Adding $2 n_0$ gives
$$
\operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k - 1) b + \max_{0 \le n_0 \le \min(b,\, k - 1)} \min\!\bigl(b + n_0,\; k(k - 1) - (2k - 3) n_0 + n_0^2\bigr).
$$
Now let $k \ge 3$ and denote $Q(n_0) := k(k - 1) - (2k - 3) n_0 + n_0^2$.
- If $b \le k - 1$, then at $n_0 = b$ we have $b + n_0 = 2b \le Q(b)$ (since $Q(b) - 2b = (k - b)(k - 1 - b) \ge 0$), giving $\operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k - 1)b + 2b = (k + 1)b$.
- For $n_0 \in \{0, \dots, k - 1\}$, $Q(n_0)$ is strictly convex in $n_0$, with $Q(0) = k(k - 1)$ and $Q(k - 1) = 2(k - 1) < k(k - 1)$ (as $k \ge 3$). Hence $Q(n_0) < k(k - 1)$ for every $n_0 \in \{1, \dots, k - 1\}$. Consequently, $W_k(G) \le k(k - 1)$ always, with equality if and only if $n_0 = 0$, $s = k$, and $n_i = k - 1$ for all $k$ active types (leaving a unique vertex $v_0 \in A$ with $n_{v_0} = 0$, so every $v \in B_{\ge k}$ contains $v_0$). For $b \ge k(k - 1)$, $n_0 = 0$ attains $k(k - 1)$, yielding $\operatorname{ex}(K_{k+1, b}, \mathcal{R}_k) = (k - 1)(b + k)$ and uniqueness of the star. $\square$

---

## 4. Proof of Theorem 3 ($a = k + 2$, All $k \ge 3$)

Let $k \ge 3$, $A = \{1, 2, \dots, k + 2\}$, and let $G = (A, B, E)$ be an $\mathcal{R}_k$-free bipartite graph. Classify vertices of $B_{\ge k}$ by their missing vertices in $A$:
- $f := n_{\mathrm{full}} \ge 0$ vertices of degree $k + 2$ (weight $3$ each in $W_k(G)$);
- $n_u \ge 0$ vertices of degree $k + 1$ with $N_G(v) = A \setminus \{u\}$ for each $u \in A$ (weight $2$ each);
- $m_e \ge 0$ vertices of degree $k$ with $N_G(v) = A \setminus e$ for each pair $e \in \binom{A}{2}$ (weight $1$ each).

Thus
$$
W_k(G) = 3 f + 2 \sum_{u \in A} n_u + \sum_{e \in \binom{A}{2}} m_e.
$$
Let $M$ denote the loopless multigraph on vertex set $A$ in which each pair $e \in \binom{A}{2}$ has multiplicity $m_e$, so $e(M) = \sum_e m_e$, and let $H$ be the underlying simple graph of $M$ with $E(H) := \{e \in \binom{A}{2} : m_e \ge 1\}$. Set $U := \{u \in A : n_u \ge 1\}$ and $p := |U|$.

### Step 1: Three necessary conditions for $\mathcal{R}_k$-freeness
Because $G$ is $\mathcal{R}_k$-free, the following three conditions hold:
- **(C1) No $K_{k, k}$ on $A \setminus \{u, v\}$:** Every vertex of type full, $u$, $v$, or $\{u, v\}$ is adjacent to all of $A \setminus \{u, v\}$. Hence for every pair $\{u, v\} \in \binom{A}{2}$,
  $$
  f + n_u + n_v + m_{\{u, v\}} \le k - 1. \tag{C1}
  $$
- **(C2) No $k$-regular subgraph on $A \setminus \{u\}$:** Restricting $G$ to $(A \setminus \{u\}) \times B$, the full vertices and type-$u$ vertices are adjacent to all of $A \setminus \{u\}$ (count $f + n_u$), while for each $x \in A \setminus \{u\}$ the vertices of type $x$ and type $\{u, x\}$ miss only $x$ inside $A \setminus \{u\}$ (count $n_x + m_{\{u, x\}}$). Applying Theorem 2(2) on $A \setminus \{u\}$ yields
  $$
  f + n_u + \sum_{x \in A \setminus \{u\}} \mathbf{1}_{\{n_x + m_{\{u, x\}} \ge 1\}} \le k \qquad (\forall u \in A). \tag{C2}
  $$
- **(C3) No $k$-regular subgraph on all of $A$:** Any subset $B' \subseteq B_{\ge k}$ of size $k + 2$ can support a $k$-regular subgraph on $A \sqcup B'$ if and only if each $v \in B'$ can choose a pair $e'(v) \in \binom{A}{2}$ containing $A \setminus N_G(v)$ (so $e'(v) = e$ if $v$ has type $e$; $e'(v) = \{u, x\}$ for some $x \neq u$ if $v$ has type $u$; and $e'(v)$ is arbitrary if $v$ is full) such that every $u \in A$ lies in exactly $(k + 2) - k = 2$ chosen pairs—i.e., the chosen pairs form a **spanning $2$-regular sub-multigraph ($2$-factor)** on $A$. In particular, $M$ itself has **no $2$-factor**!

When $f = 0$ and $p = 0$, conditions (C1)–(C3) are also **sufficient** for $G$ to be $\mathcal{R}_k$-free: (C1) becomes $m_e \le k - 1$, (C2) becomes $\deg_H(u) \le k$ for all $u \in A$, and (C3) says $M$ has no $2$-factor. (Indeed, any $k$-regular subgraph on $A' \sqcup B'$ must have $|A'| \in \{k, k+1, k+2\}$, corresponding respectively to $m_e \ge k$, $\deg_H(u) = k + 1$, and a $2$-factor of $M$.)

### Step 2: Tutte's $2$-factor obstruction and a general edge bound
By Tutte's $f$-factor theorem for loopless multigraphs (Tutte 1952; Lovász–Plummer, *Matching Theory*, Theorem 10.1.1) with $f(v) \equiv 2$, a loopless multigraph $L$ on $N$ vertices has **no $2$-factor** if and only if there exist disjoint vertex subsets $S, T \subseteq V(L)$ such that
$$
\delta_L(S, T) := q_L(S, T) + \sum_{v \in T} \bigl(2 - \deg_{L - S}(v)\bigr) - 2|S| > 0,
$$
where $q_L(S, T)$ is the number of connected components $C$ of $L - (S \cup T)$ for which $2|C| + e_L(C, T)$ is odd—equivalently, $e_L(C, T)$ is odd. Using $\sum_{v \in T} \deg_{L - S}(v) = 2 e_L(T) + \sum_C e_L(C, T)$, we rewrite
$$
\delta_L(S, T) = 2|T| - 2|S| - 2 e_L(T) - \sum_C \bigl(e_L(C, T) - \mathbf{1}_{e_L(C, T) \text{ odd}}\bigr).
$$
Every term on the right is even, so $\delta_L(S, T) > 0$ is equivalent to $\delta_L(S, T) \ge 2$, i.e.,
$$
2 e_L(T) + \sum_C \bigl(e_L(C, T) - \mathbf{1}_{e_L(C, T) \text{ odd}}\bigr) \le 2(|T| - |S| - 1). \tag{$\star$}
$$
Set $s := |S|$, $t := |T|$, $R := V(L) \setminus (S \cup T)$, $r := |R| = N - s - t$, and $q := q_L(S, T)$. Since the left side of $(\star)$ is non-negative, $t \ge s + 1$.

**Lemma 4.1 (Edge bound from a Tutte obstruction).** *Let $k \ge 3$ and let $L$ be a loopless multigraph on $N$ vertices with all edge multiplicities $\le k - 1$ and no $2$-factor, witnessed by disjoint $(S, T)$ satisfying $(\star)$. Let $d_0 \in \{0, \lceil s/2 \rceil\}$ be any integer such that the underlying simple graph of $L$ misses at least $d_0$ edges incident to $S$. Then*
$$
e(L) \;\le\; (k - 1)\left[\binom{N - t}{2} + s t - d_0\right] + \begin{cases} t - s - 1 & \text{if } r = 0, \\ 2(t - s - 1) + 1 & \text{if } r \ge 1. \end{cases}
$$

*Proof.* Partition $E(L)$ into edges inside $S \cup R$, edges between $S$ and $T$, and edges in $T$ or between $R$ and $T$.
- Let $c \ge q$ be the number of connected components of $L[R]$. By convexity of $x \mapsto \binom{x}{2}$, $L[R]$ contains at most $\binom{r - c + 1}{2}$ distinct adjacent pairs, so it misses at least $\binom{r}{2} - \binom{r - c + 1}{2} = \frac{(c - 1)(2r - c)}{2} \ge \max(0, c - 1) \ge \max(0, q - 1)$ pairs inside $R$. Because $S \cap R = \emptyset$, these missing pairs inside $R$ are completely disjoint from the $d_0$ missing pairs incident to $S$. Since every present pair has multiplicity $\le k - 1$,
  $$
  e_L(S \cup R) + e_L(S, T) \le (k - 1)\left[\binom{s + r}{2} + s t - d_0 - \max(0, q - 1)\right].
  $$
- If $r = 0$, then $e_L(R, T) = 0$ and $q = 0$, so $(\star)$ gives $e_L(T) \le t - s - 1$.
- If $r \ge 1$, then $(\star)$ gives $e_L(T) + e_L(R, T) \le 2 e_L(T) + \sum_C e_L(C, T) \le 2(t - s - 1) + q$. Combining with $-(k - 1)\max(0, q - 1)$ and noting that for $k \ge 3$ and every integer $q \ge 0$,
  $$
  q - (k - 1)\max(0, q - 1) \le 1
  $$
  (equality at $q = 1$; for $q \ge 2$, $q - (k - 1)(q - 1) = 1 - (k - 2)(q - 1) \le 0 < 1$) yields the claimed bound. $\square$

**Lemma 4.2 ($k$-vertex multigraphs with no $2$-factor).** *Let $k \ge 3$ and let $L$ be a loopless multigraph on $N = k$ vertices with all edge multiplicities $\le k - 1$ and no $2$-factor. Then*
$$
e(L) \le (k - 1)\binom{k - 1}{2} + (k - 1).
$$

*Proof.* Apply Lemma 4.1 with $N = k$ and $d_0 = 0$, for a Tutte pair $(S, T)$ with $s \ge 0$, $t \ge s + 1$, $r = k - s - t \ge 0$.
- **Case $t = 1$ ($s = 0$, $r = k - 1$):** Lemma 4.1 gives $e(L) \le (k - 1)\binom{k - 1}{2} + 1 \le (k - 1)\binom{k - 1}{2} + (k - 1)$.
- **Case $t \ge 2$, $r \ge 1$:** For fixed $t$, $U(s, t) := (k - 1)[\binom{k - t}{2} + s t] + 2(t - s - 1) + 1$ increases with $s$ since $(k - 1) t - 2 \ge 2(2) - 2 > 0$. Thus $s \le s_{\max} := \min(t - 1, k - 1 - t)$.
  - If $2 \le t \le \lfloor k/2 \rfloor$ (so $k \ge 4$, $s_{\max} = t - 1$), $h(t) := \binom{k - t}{2} + t(t - 1)$ is convex in $t$. At $t = 2$, $h(2) = \binom{k - 2}{2} + 2 = \binom{k - 1}{2} - (k - 4) \le \binom{k - 1}{2}$. At $t = \lfloor k/2 \rfloor$: $h(2) = 3 = \binom{3}{2}$ ($k = 4$), $h(2) = 5 < 6$ ($k = 5$), and for $k \ge 6$, $h(\lfloor k/2 \rfloor) \le \frac{3k^2 - 6k}{8} \le \frac{4k^2 - 12k + 8}{8} = \binom{k - 1}{2}$ since $(k - 2)(k - 4) \ge 0$. Adding $+1 \le k - 1$ gives the bound.
  - If $\lfloor k/2 \rfloor + 1 \le t \le k - 1$ ($s = s_{\max} = k - 1 - t \in \{0, \dots, \lfloor (k - 3)/2 \rfloor\}$, $r = 1$), $U(s) := (k - 1)[s(k - \frac{1}{2}) - \frac{1}{2} s^2] + 2(k - 2 - 2s) + 1$ has forward difference $(k - 1)(k - 1 - s) - 4 \ge 2(2) - 4 = 0$, so it is maximized at $s = \lfloor (k - 3)/2 \rfloor$: direct check gives $3 \le 4$ ($k=3$), $5 \le 12$ ($k=4$), $19 \le 28$ ($k=5$), and for $k \ge 6$, $s \le \frac{k-3}{2}$ gives $\binom{k-1}{2} - [s(k - \frac{1}{2}) - \frac{1}{2}s^2] \ge \frac{k^2 - 4k + 11}{8}$, whence $(k - 1)\frac{k^2 - 4k + 11}{8} + (k - 1) - (2k - 3) = \frac{k^3 - 5k^2 + 7k + 5}{8} > 0$.
- **Case $t \ge 2$, $r = 0$:** Here $s = k - t \in \{0, \dots, \lfloor (k - 1)/2 \rfloor\}$ and $V(s) := (k - 1)[s(k - \frac{1}{2}) - \frac{1}{2} s^2] + (k - 1 - 2s)$ has forward difference $(k - 1)(k - 1 - s) - 2 \ge 2 > 0$, so it is maximized at $s = \lfloor (k - 1)/2 \rfloor$.
  - If $k$ is odd ($s = \frac{k-1}{2}$): $V(s) = (k - 1)\frac{3k^2 - 4k + 1}{8}$, and $\bigl(\binom{k - 1}{2} + 1\bigr) - \frac{3k^2 - 4k + 1}{8} = \frac{(k - 3)(k - 5)}{8} \ge 0$ for every odd $k \ge 3$.
  - If $k$ is even ($s = \frac{k-2}{2}$): $V(s) = (k - 1)\frac{3k^2 - 6k}{8} + 1$, and $\binom{k - 1}{2} - \frac{3k^2 - 6k}{8} = \frac{(k - 2)(k - 4)}{8} \ge 0$ for every even $k \ge 4$, with $1 \le k - 1$. $\square$

### Step 3: Regime 1 ($f = 0$ and $p = 0$) — Exact bound and uniqueness
Assume $f = 0$ and $n_u = 0$ for all $u \in A$, so $W_k(G) = e(M)$. By (C2), $\deg_H(u) \le k$ for every $u \in A$, whereas $|A \setminus \{u\}| = k + 1$; hence every vertex of $S$ is incident to at least one pair missing from $H$. Since each missing pair touches at most two vertices of $S$, at least $d_0 := \lceil s/2 \rceil$ pairs incident to $S$ are missing from $H$. Apply $(\star)$ and Lemma 4.1 with $N = k + 2$ and $d_0 = \lceil s/2 \rceil$ to a Tutte obstruction $(S, T)$ of $M$:

1. **Case $t = 1$ ($s = 0$, $r = k + 1$, $T = \{v_0\}$):** By $(\star)$, $e_M(C, \{v_0\}) \in \{0, 1\}$ for every component $C$ of $M - \{v_0\}$.
   - If $M - \{v_0\}$ is connected and $e_M(R, \{v_0\}) = 0$, then $e(M) \le (k - 1)\binom{k + 1}{2}$, with equality **if and only if** $M = (k - 1)\cdot(K_{k+1} \cup K_1)$ (the star).
   - If $M - \{v_0\}$ is connected and $e_M(R, \{v_0\}) = 1$, say on $\{v_0, u\}$ with multiplicity $1$, then $\deg_H(u) \le k$ forces $u$ to miss at least one pair inside $R = A \setminus \{v_0\}$, so $e(M) \le (k - 1)(\binom{k+1}{2} - 1) + 1 = (k - 1)\binom{k+1}{2} - (k - 2) < (k - 1)\binom{k+1}{2}$.
   - If $M - \{v_0\}$ has $c \ge 2$ components, it misses at least $\binom{k+1}{2} - \binom{k}{2} = k$ pairs while $e_M(R, \{v_0\}) \le c \le k + 1$, giving $e(M) \le (k - 1)\binom{k+1}{2} - (k^2 - 2k - 1) < (k - 1)\binom{k+1}{2}$ (as $k^2 - 2k - 1 \ge 2$ for $k \ge 3$).

2. **Case $t \ge 2$ and $r \ge 1$:** By Lemma 4.1, $e(M) \le U(s, t) := (k - 1)[\binom{k + 2 - t}{2} + s t - \lceil s/2 \rceil] + 2(t - s - 1) + 1$. Increasing $s$ by $1$ changes $U(s, t)$ by at least $(k - 1)(t - 1) - 2 \ge 0$, so $U(s, t) \le U(s_{\max}, t)$ where $s_{\max} = \min(t - 1, k + 1 - t)$.
   - *Subcase $2 \le t \le \lfloor (k + 2)/2 \rfloor$ ($s_{\max} = t - 1$):* Here $\lceil s_{\max}/2 \rceil \ge 1$, and $\phi(t) := \binom{k + 2 - t}{2} + t(t - 1)$ is strictly convex in $t$. At $t = 2$, $U(1, 2) = (k - 1)(\binom{k+1}{2} - (k - 1)) + 1 < (k - 1)\binom{k+1}{2}$. At $t = \lfloor (k + 2)/2 \rfloor$: $k = 3$ has $t = 2$; $k = 4$ gives $U(2, 3) = 25 < 30$; for $k \ge 5$, $\phi(t) \le \frac{3k^2 + 6k}{8}$, so $\binom{k+1}{2} - (\phi(t) - 1) \ge \frac{k^2 - 2k + 8}{8} > 2$, whence $U(t - 1, t) < (k - 1)\binom{k+1}{2}$.
   - *Subcase $\lfloor (k + 2)/2 \rfloor + 1 \le t \le k + 1$ ($s = s_{\max} = k + 1 - t \in \{0, \dots, \lfloor (k - 1)/2 \rfloor\}$, $r = 1$):* Here $\binom{k + 2 - t}{2} + s t = s(k + \frac{3}{2}) - \frac{1}{2} s^2 \le \frac{3k^2 + 4k - 7}{8}$ (evaluated at $s = \frac{k - 1}{2}$), which is at least $\frac{k^2 + 7}{8}$ below $\binom{k+1}{2}$, while $2(t - s - 1) + 1 \le 2k + 1$. For $k \ge 5$, $(k - 1)\frac{k^2 + 7}{8} - (2k + 1) = \frac{k^3 - k^2 - 9k - 15}{8} > 0$. Direct check at $k = 3$ ($s \in \{0, 1\}$ gives $7, 9 < 12$) and $k = 4$ ($s \in \{0, 1\}$ gives $9, 17 < 30$) gives strict inequality throughout.

3. **Case $t \ge 2$ and $r = 0$:** Here $s = k + 2 - t \in \{0, \dots, \lfloor (k + 1)/2 \rfloor\}$ and Lemma 4.1 gives
   $$
   e(M) \le V(s) := (k - 1)\left[s\left(k + \frac{3}{2}\right) - \frac{1}{2} s^2 - \left\lceil \frac{s}{2} \right\rceil\right] + (k + 1 - 2s).
   $$
   For $k \ge 4$ and $0 \le s \le \lfloor (k + 1)/2 \rfloor - 1$, $V(s + 1) - V(s) \ge (k - 1)(k - s) - 2 \ge \frac{3(3)}{2} - 2 > 0$, so $V$ is strictly increasing in $s$. For $k = 3$, direct evaluation gives $V(0) = 4$, $V(1) = 8$, $V(2) = 12$. At the endpoint $s = \lfloor (k + 1)/2 \rfloor$:
   - If $k = 3$ ($s = 2, t = 3$): $V(2) = 12 = (k - 1)\binom{k + 1}{2}$. Equality requires $e_M(T) = 0$, every pair between $S$ and $T$ to have multiplicity $2$, and the unique pair inside $S$ to be missing (so each vertex of $S$ has degree $3 \le k$ in $H$): hence $M = 2 \cdot K_{2, 3}$ uniquely!
   - If $k = 5$ ($s = 3, t = 4$): $V(3) = 4(15 - 2) + 0 = 52 < 60$.
   - If $k \ge 7$ is odd ($s = \frac{k + 1}{2}$): $s(k + \frac{3}{2}) - \frac{1}{2} s^2 = \frac{3k^2 + 8k + 5}{8} < \frac{4k^2 + 4k}{8} = \binom{k + 1}{2}$ (difference $\frac{(k - 5)(k + 1)}{8} > 0$), and $k + 1 - 2s = 0$, giving $V(s) < (k - 1)\binom{k + 1}{2}$.
   - If $k \ge 4$ is even ($s = \frac{k}{2} \ge 2$): $s(k + \frac{3}{2}) - \frac{1}{2} s^2 - \lceil s/2 \rceil \le \frac{3k^2 + 6k}{8} - 1 = \binom{k + 1}{2} - \frac{k^2 - 2k + 8}{8} \le \binom{k + 1}{2} - 2$, so $V(s) \le (k - 1)\binom{k + 1}{2} - 2(k - 1) + 1 < (k - 1)\binom{k + 1}{2}$.

This proves Regime 1 completely, including uniqueness of $K_{k+1} \cup K_1$ for $k \ge 4$ and of $\{K_4 \cup K_1, K_{2, 3}\}$ for $k = 3$.

### Step 4: Regime 2 ($f \ge 1$) — Strict inequality
Assume $f \ge 1$. By (C1), $f + n_u + n_v \le k - 1$ for all $u \neq v$; in particular $f \in \{1, \dots, k - 1\}$, $n_u \le k - 1 - f$, and at most one vertex $u \in A$ can have $n_u > (k - 1 - f)/2$. By (C2), $\deg_H(u) \le k - f - n_u$ for every $u \in A$. Summing (C1) over edges of $H$:
$$
e(M) = \frac{1}{2} \sum_{u \in A} \sum_{v \in N_H(u)} m_{\{u, v\}} \le \frac{1}{2} \sum_{u \in A} \deg_H(u)(k - 1 - f - n_u) \le \frac{1}{2} \sum_{u \in A} (k - f - n_u)(k - 1 - f - n_u),
$$
so $W_k(G) \le 3 f + \sum_{u \in A} \phi_f(n_u)$, where $\phi_f(x) := 2 x + \frac{1}{2}(k - f - x)(k - 1 - f - x)$ is convex on $[0, k - 1 - f]$.
- If $f = k - 1$: $n_u = m_e = 0$, so $W_k(G) = 3(k - 1) < (k - 1)\binom{k + 1}{2}$ (as $\binom{k+1}{2} \ge 6 > 3$).
- If $f = k - 2$: $n_u + n_v \le 1$, so at most one $u_1$ has $n_{u_1} = 1$ (rest $0$).
  - If $n_{u_1} = 1$, then $m_{\{u_1, x\}} = 0$ for all $x$, and by (C2) every $v \neq u_1$ has $\deg_H(v) \le k - f - 1 = 1$ with $m_e \le 1$, so $e(M) \le \lfloor (k + 1)/2 \rfloor$ and $W_k(G) \le 3(k - 2) + 2 + \frac{k + 1}{2} = \frac{7k - 7}{2} < \frac{(k - 1)k(k + 1)}{2}$.
  - If all $n_u = 0$, then $\deg_H(v) \le 2$ and $m_e \le 1$, so $e(M) \le k + 2$ and $W_k(G) \le 4k - 4 < \frac{(k - 1)k(k + 1)}{2}$.
- If $f = k - 3$ ($k \ge 4$): $\phi_{k-3}(0) = 3$, $\phi_{k-3}(1) = 3$, $\phi_{k-3}(2) = 4$, and at most one vertex has $n_u = 2$ (as $n_u + n_v \le 2$), so $W_k(G) \le 3(k - 3) + 4 + 3(k + 1) = 6k - 2 < \frac{(k - 1)k(k + 1)}{2}$ (for $k \ge 4$, $22 < 30$ and the cubic grows faster).
- If $1 \le f \le k - 4$ ($k \ge 5$): $\phi_f(0) - \phi_f(k - 1 - f) = \frac{1}{2}(k - 1 - f)(k - f - 4) \ge 0$, so $\phi_f(n_u) \le \phi_f(0)$ for all $u \in A$, giving
  $$
  W_k(G) \le \Psi(f) := 3 f + \frac{k + 2}{2}(k - f)(k - 1 - f).
  $$
  Since $\Psi$ is convex on $[1, k - 4]$, it is bounded by its endpoints: $\Psi(1) = (k - 1)\binom{k + 1}{2} - \frac{k^2 + 3k - 10}{2} < (k - 1)\binom{k + 1}{2}$, and $\Psi(k - 4) = 9k < \frac{(k - 1)k(k + 1)}{2}$ for all $k \ge 5$.

### Step 5: Regime 3 ($f = 0$ and $p = |U| \ge 1$) — Strict inequality
Assume $f = 0$ and $U = \{u \in A : n_u \ge 1\}$ has size $p \ge 1$.

- **Subcase 3a ($p = 1$, say $U = \{v_0\}$ with $n_{v_0} = x \in \{1, \dots, k - 1\}$):**
  - If $x = 1$ and $e_M(v_0) = 0$: by (C2) at every $u \in A \setminus \{v_0\}$, $\deg_{H - \{v_0\}}(u) \le k - 1$, so $e(M) \le \frac{k - 1}{2}(k + 1)(k - 1)$ and $W_k(G) \le 2 + \frac{(k - 1)^2(k + 1)}{2} = (k - 1)\binom{k + 1}{2} - \frac{k^2 - 5}{2} < (k - 1)\binom{k + 1}{2}$ for all $k \ge 3$.
  - Otherwise $x + e_M(v_0) \ge 2$.
    - If $k = 3$: by (C2), every $u \in A \setminus \{v_0\}$ has $\deg_{H - \{v_0\}}(u) \le 2$, so $H - \{v_0\}$ is a subgraph of $C_4$ or $K_3 \cup K_1$. If $|E(H - \{v_0\})| \le 3$, then $e(M - \{v_0\}) \le 6$, while $2x + e_M(v_0) \le 2x + (3 - x)(2 - x) \le 4$, giving $W_3(G) \le 10 < 12$. If $|E(H - \{v_0\})| = 4$, then $H - \{v_0\} = C_4$:
      - if $e_M(v_0) \ge 1$ (say edge $\{v_0, a\}$), let $b$ be a neighbor of $a$ on $C_4$ and assign a type-$v_0$ vertex to $\{v_0, b\}$; together with the $3$-edge path from $a$ to $b$ along $C_4$, this gives a spanning $5$-cycle ($2$-factor), contradicting (C3)!
      - if $e_M(v_0) = 0$ and $x = 2$, assigning the two type-$v_0$ vertices to $\{v_0, a\}$ and $\{v_0, b\}$ for any adjacent $a, b$ on $C_4$ again produces a spanning $5$-cycle, contradicting (C3)!
    - If $k \ge 4$: pick $a \in A \setminus \{v_0\}$ such that either $\{v_0, a\} \in E(H)$ (if $e_M(v_0) \ge 1$) or $a$ is arbitrary (if $x \ge 2$). Pairing $\{v_0, a\}$ with a type-$v_0$ vertex assigned to $\{v_0, a\}$ (or pairing two type-$v_0$ vertices both assigned to $\{v_0, a\}$) forms a $2$-cycle on $\{v_0, a\}$. By (C3), the $k$-vertex multigraph $M'' := M - \{v_0, a\}$ has **no $2$-factor**, so Lemma 4.2 gives $e(M'') \le (k - 1)\binom{k - 1}{2} + (k - 1)$. By (C2) at $a$, $\deg_{H - \{v_0\}}(a) \le k - 1$, so $a$ has at most $(k - 1)^2$ incident edges in $M - \{v_0\}$. By (C2) at $v_0$, $\deg_H(v_0) \le k - x$, each edge of multiplicity $\le k - 1 - x$ by (C1), so $e_M(v_0) \le (k - x)(k - 1 - x)$. Notice $2x + (k - x)(k - 1 - x)$ is convex on $[1, k - 1]$ and bounded by $\max(2 + (k - 1)(k - 2),\; 2(k - 1)) = 2 + (k - 1)(k - 2)$ for all $k \ge 4$. Summing yields
      $$
      W_k(G) \le (k - 1)\binom{k - 1}{2} + (k - 1) + (k - 1)^2 + (k - 1)(k - 2) + 2 = (k - 1)\binom{k + 1}{2} - (k - 3) < (k - 1)\binom{k + 1}{2}.
      $$

- **Subcase 3b ($p \ge 2$, all $k \ge 3$):** Pick any two distinct vertices $u_1, u_2 \in U$ (so $n_{u_1}, n_{u_2} \ge 1$) and set $U' := U \setminus \{u_1, u_2\}$. Assigning one type-$u_1$ vertex and one type-$u_2$ vertex both to $\{u_1, u_2\}$ forms a $2$-cycle on $\{u_1, u_2\}$; hence by (C3) the $k$-vertex multigraph $M'' := M - \{u_1, u_2\}$ has **no $2$-factor**, so Lemma 4.2 gives $e(M'') \le (k - 1)\binom{k - 1}{2} + (k - 1)$.
  Now bound all edges of $M$ incident to $\{u_1, u_2\}$:
  - By (C1), $m_{\{u_1, u_2\}} \le k - 1 - n_{u_1} - n_{u_2}$.
  - Let $S_1 := \{x \in A \setminus \{u_1, u_2\} : n_x + m_{\{u_1, x\}} \ge 1\}$. Clearly $U' \subseteq S_1$, and since $n_{u_2} \ge 1$, (C2) at $u_1$ yields $|S_1| \le k - 1 - n_{u_1}$. For every $x \in S_1$, (C1) gives $m_{\{u_1, x\}} \le k - 1 - n_{u_1} - n_x$ (which remains valid when $m_{\{u_1, x\}} = 0$, since $n_{u_1} + n_x \le k - 1$). Therefore
    $$
    \sum_{x \in A \setminus \{u_1, u_2\}} m_{\{u_1, x\}} \le \sum_{x \in S_1} (k - 1 - n_{u_1} - n_x) \le (k - 1 - n_{u_1})^2 - \sum_{v \in U'} n_v.
    $$
  - Symmetrically, $\sum_{x \in A \setminus \{u_1, u_2\}} m_{\{u_2, x\}} \le (k - 1 - n_{u_2})^2 - \sum_{v \in U'} n_v$.
  Adding $2\sum_{u \in U} n_u = 2(n_{u_1} + n_{u_2}) + 2\sum_{v \in U'} n_v$, the terms $\sum_{v \in U'} n_v$ **cancel identically**, leaving
  $$
  W_k(G) \le (k - 1)\binom{k - 1}{2} + (k - 1) + Q(n_{u_1}, n_{u_2}),
  $$
  where $Q(x, y) := (k - 1) + (x + y) + (k - 1 - x)^2 + (k - 1 - y)^2$ on the integer triangle $\Delta := \{(x, y) : x \ge 1,\; y \ge 1,\; x + y \le k - 1\}$. Because $Q$ is strictly convex on $\Delta$, it achieves its maximum at a vertex of $\Delta$: $Q(1, 1) = 2k^2 - 7k + 9$ and $Q(1, k - 2) = Q(k - 2, 1) = k^2 - 2k + 3$, with $Q(1, 1) - Q(1, k - 2) = (k - 2)(k - 3) \ge 0$ for all $k \ge 3$. Substituting $Q \le 2k^2 - 7k + 9$ yields
  $$
  W_k(G) \le (k - 1)\binom{k - 1}{2} + (k - 1) + (2k^2 - 7k + 9) = (k - 1)\binom{k + 1}{2} - (3k - 7) < (k - 1)\binom{k + 1}{2}
  $$
  for every $k \ge 3$ (as $3k - 7 \ge 2$).

Combining Steps 3, 4, and 5 with Theorem 1(3) completes the proof of Theorem 3. $\square$

---

## 5. Honest Scope, Credits, and Open Questions

- **What is not ours:**
  - Resolution of the printed Erdős–Sauer problem #182 up to constants: Pyber (1985), Pyber–Rödl–Szemerédi (1995), Janzer–Sudakov (2023), and Chakraborti–Janzer–Methuku–Montgomery (2024/2026).
  - Tutte's $f$-factor theorem for loopless multigraphs (Tutte 1952; Lovász–Plummer, *Matching Theory*, Theorem 10.1.1).
  - Existing MathMining partial results on #182: small-order exact values $\operatorname{ex}(n, \mathcal{R}_3)$ for $n \le 9$ (David Balsa, Dec 2026) and regular-graph covering fraction $\varepsilon_k(d)$ (ToskElCalcetin, Dec 2026).
- **Natural open question raised by Theorems 1–3:**
  Our Theorems 1(4), 2, and 3 prove the **Star Equality** $c(a, k) = (k - 1)\binom{a - 1}{k - 1}$ for all $k = 2$ (all $a \ge 2$) and for all $k \ge 3$ when $a \in \{k, k + 1, k + 2\}$. Does $c(a, k) = (k - 1)\binom{a - 1}{k - 1}$ continue to hold for $a \ge k + 3$ (in particular $c(6, 3) = 20$), or does a non-star hypergraph construction surpass the star for sufficiently large $a$?

---

## 6. Verification

Two independent pure Python 3 standard-library scripts (`verify_all.py` and `verify_independent.py`) verify our exact formulas against brute-force / backtracking graph solvers, verify all algebraic bounds and Tutte obstructions across $k \le 80$, confirm uniqueness at $a = k + 1$ and $a = k + 2$, and include explicit positive and negative (planted-fault) controls. Neither script uses external packages or `assert`. Reproduce with `sh run_all.sh`.
