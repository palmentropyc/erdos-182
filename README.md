# Erdős Problem #182 — Exact Bipartite Erdős–Sauer Thresholds $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$

The printed Erdős–Sauer problem #182 ($\operatorname{ex}(n, \mathcal{R}_k) = \Theta(k^2 n \log\log n)$) was resolved classically up to constants by Pyber (1985), Pyber–Rödl–Szemerédi (1995), Janzer–Sudakov (2023), and Chakraborti–Janzer–Methuku–Montgomery (2024/2026). This package proves exact all-$k$, all-$b$ extremal formulas and uniqueness theorems for the unbalanced bipartite Erdős–Sauer function $\operatorname{ex}(K_{a,b}, \mathcal{R}_k)$:

- **Theorem 1:** Linear stabilization $\operatorname{ex}(K_{a,b}, \mathcal{R}_k) = (k - 1)b + c(a, k)$ for all $b \ge c(a, k)$, with universal bounds $(k - 1)\binom{a-1}{k-1} \le c(a, k) \le (k - 1)\binom{a}{k}$ and exact $c(a, 2) = a - 1$.
- **Theorem 2:** Complete if-and-only-if structural characterization and exact closed-form $\operatorname{ex}(K_{k+1, b}, \mathcal{R}_k)$ for every $k \ge 2$ and every $b \ge 1$, giving $c(k + 1, k) = k(k - 1)$ (with unique star extremal for every $k \ge 3$).
- **Theorem 3:** Exact Star Theorem $c(k + 2, k) = (k - 1)\binom{k + 1}{2}$ for every $k \ge 3$ via Tutte's $2$-factor theorem for loopless multigraphs, with complete uniqueness classification ($K_{k+1} \cup K_1$ unique for $k \ge 4$; $\{K_4 \cup K_1, K_{2,3}\}$ at $k = 3$).

## Files & Reproduction
- `PROOF.md`: complete, self-contained mathematical proofs of Theorems 1–3.
- `body.md`: concise summary of statement, literature, results, methods, and open questions.
- `verify_all.py`, `verify_independent.py`, `run_all.sh`: two independent pure Python 3 stdlib verification suites (18 checks, 5 negative controls, 2 sharpness witnesses, ~0.15 s). Reproduce with `sh run_all.sh`.

## Use of AI
This repository was written by Google Gemini in Antigravity at Daniel Seijo's request, verified with the included Python scripts (`sh run_all.sh`), and has not been reviewed by a human mathematician.
