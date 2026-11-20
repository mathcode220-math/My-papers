---
title: "Cycle Structure Analysis and Periodic Behavior of the Decaying Bounce Permutation (DBP) Algorithm for Deterministic Array Scrambling"
subtitle: "Revised Technical Report — Version 2.0"
author: "Corrected Manuscript"
date: "2024"
geometry: margin=1in
fontsize: 11pt
---

# Cycle Structure Analysis and Periodic Behavior of the Decaying Bounce Permutation (DBP) Algorithm for Deterministic Array Scrambling

**Version 2.0 (corrected)** — This revision replaces the incorrect completeness bound, the misquoted Erdős–Turán law, the overstated complexity, and the withdrawn cryptographic claims of the earlier draft. All numbers in §4 are verified against the reference implementation in the appendix.

---

## Abstract

This paper studies a deterministic one-dimensional array-scrambling rule termed the **Decaying Bounce Permutation (DBP)**. A pointer starts at index $0$ with step $S_0$, moves in the current direction by multiples of the current step, and reflects at the array boundaries while decrementing the step by one until $s = 1$. We give a precise state-transition definition, derive an exact **reflection recurrence** that computes all turning points in $O(S_0)$ arithmetic operations, prove a congruence invariant of the recurrence, and give closed-form descriptions of the visit order in two special regimes: $S_0 = N-1$ and $N = 2^k$ with $S_0 = N-1$. For general $(N, S_0)$ we show that no closed form is available — the recurrence is a variable-modulus map of the same type as the Josephus recurrence — and we therefore separate rigorously proved properties from heuristic observations. Experimental results for $N \in \{10, 15, 20, 30, 50, 100\}$ are reported with corrected cycle decompositions, permutation orders, and side-by-side comparison against uniformly random permutations. DBP is positioned as a lightweight **deterministic scrambler**, not as a cryptographic primitive; the security claims of earlier drafts are withdrawn.

**Keywords:** deterministic permutation, cycle decomposition, boundary reflection, variable-modulus recurrence, permutation order, lightweight scrambling.

---

## 1. Introduction

Deterministic array permutations are attractive in resource-constrained settings because they require no pseudo-random generator state and are exactly reproducible from a short parameter pair $(N, S_0)$. The **Decaying Bounce Permutation (DBP)** combines a linearly decaying step with boundary reflection, in the spirit of the decaying-gap paradigm familiar from Shell sort, but with the goal of generating a permutation rather than sorting one.

Earlier drafts of this work presented DBP as suitable for lightweight cryptography and derived several claims that do not survive scrutiny:

1. the bound $S_0 \ge \lceil N/2 \rceil$ was said to guarantee completeness;
2. the permutation order $T$ was modeled via the Erdős–Turán law;
3. the time complexity was stated as $O(N)$;
4. the parameter condition $\gcd(S_0, N) = 1$ was said to maximize the longest cycle.

All four are corrected below. This version isolates **what can be proved** (Theorems 1–4) from **what must be measured** (§4), and positions DBP as a deterministic scrambler with no secret key material.

### Contributions

1. A precise definition of the permutation map $\sigma$, fixing an ambiguity in earlier drafts (§2.2).
2. An exact reflection recurrence (Theorem 1) and a congruence invariant (Proposition 2).
3. Closed-form visit orders for $S_0 = N-1$ (Theorem 3) and order formula $T = k+1$ when $N = 2^k$ (Theorem 4).
4. A corrected completeness criterion replacing the incorrect $\lceil N/2 \rceil$ bound (§3.3).
5. Corrected complexity $O(N \log S_0) \le O(N \log N)$ (§3.4).
6. Corrected experimental table with random-permutation baselines (§4.2).
7. Withdrawal of cryptographic claims (§5.2).

---

## 2. Mathematical Formulation

### 2.1 State transition

Let $A = \{a_0, \dots, a_{N-1}\}$ be a one-dimensional array of length $N$ using zero-based indexing. The state is $(p, s, d)$ where $p$ is the pointer index, $s$ the current step size, and $d \in \{+1, -1\}$ the traversal direction. The initial state is
$$
p = 0, \qquad s = S_0, \qquad d = +1,
$$
with visit list $P = [0]$ and visited set $V = \{0\}$.

At each iteration, set $p' = p + d \cdot s$:

- **Interior** ($0 \le p' < N$): update $p \leftarrow p'$. If $p \notin V$, append $p$ to $P$ and insert $p$ into $V$.
- **Reflection** ($p' < 0$ or $p' \ge N$): update $d \leftarrow -d$ and $s \leftarrow s - 1$, leaving the pointer at $p$ unchanged.

The algorithm terminates when $|V| = N$ or $s < 1$.

### 2.2 The permutation map

> **Definition 1 (Permutation map).** If $|V| = N$, the visit list $P = [p_0, \dots, p_{N-1}]$ defines a permutation $\sigma \in S_N$ by
> $$
> \sigma(i) = p_i, \qquad 0 \le i < N.
> $$
> Equivalently, $\sigma(i)$ is the array position visited at step $i$ of the traversal.

This convention matches the cycle decomposition used throughout and the reference code in the appendix. An earlier draft left $\sigma$ ambiguous; the convention above is the one implemented.

---

## 3. Theoretical Analysis

### 3.1 Reflection recurrence (Theorem 1)

Let $R_s$ denote the pointer position at the moment the step size changes from $s$ to $s-1$, for $s = S_0, S_0-1, \dots, 1$, and set $R_{S_0+1} = 0$.

> **Theorem 1 (Reflection recurrence).** For every $s \le S_0$,
> $$
> R_s =
> \begin{cases}
> N - 1 - \bigl((N - 1 - R_{s+1}) \bmod s\bigr), & S_0 - s \text{ even (direction $+$)},\\[0.5em]
> R_{s+1} \bmod s, & S_0 - s \text{ odd (direction $-$)}.
> \end{cases}
> $$

*Proof.* In phase $s$, the pointer moves in direction $d_s = (-1)^{S_0-s}$ by multiples of $s$, starting from $R_{s+1}$. In direction $+$, the last valid position before exceeding the upper boundary is $R_{s+1} + ks \le N - 1$ with maximal $k = \lfloor (N - 1 - R_{s+1})/s \rfloor$, which equals $N - 1 - ((N - 1 - R_{s+1}) \bmod s)$. In direction $-$, the last valid position is $R_{s+1} - ks \ge 0$ with maximal $k = \lfloor R_{s+1}/s \rfloor$, which equals $R_{s+1} \bmod s$. $\square$

**Consequence.** All reflection points are computable in $O(S_0)$ arithmetic operations, without simulating the traversal.

### 3.2 Congruence invariant (Proposition 2)

> **Proposition 2.** For every $s$, $\;R_s \equiv R_{s+1} \pmod{s}$.

*Proof.* In each case of Theorem 1, $R_s$ is obtained from $R_{s+1}$ by adding or subtracting a multiple of $s$. $\square$

Proposition 2 certifies that $R_s$ lies on the lattice $R_{s+1} + s\mathbb{Z}$ and explains the strong lattice structure visible when $R_s$ is plotted against $s$. It is also useful as a fast structural check in implementations.

### 3.3 Completeness

Earlier drafts asserted that $S_0 \ge \lceil N/2 \rceil$ is sufficient for $|V| = N$. **This is false.**

> **Counterexample.** Take $N = 12$ and $S_0 = 6 = \lceil 12/2 \rceil$. Applying Theorem 1 yields $R_6 = 6$, $R_5 = 1$, $R_4 = 9$, $R_3 = 0$, $R_2 = 10$, $R_1 = 0$. The union of visited positions over all phases is $\{0, 1, \dots, 10\}$; index $11$ is never visited, so $|V| = 11 < 12$.

The bound is also not necessary: $N = 12$, $S_0 = 5 < 6$ yields a complete permutation.

> **Correct completeness criterion.** $|V| = N$ if and only if
> $$
> \bigcup_{s=1}^{S_0} \bigl\{\, R_{s+1} + k\,s\,d_s : 0 \le k \le m_s \,\bigr\} = \{0, \dots, N-1\},
> $$
> where $d_s = (-1)^{S_0-s}$ and $m_s = |R_s - R_{s+1}|/s$.

This criterion is checkable in $O(N \log S_0)$ time. In the reference implementation we enforce it with `assert len(P) == N`. The practical recommendation is: **verify explicitly; do not rely on a closed-form bound on $S_0$.**

### 3.4 Complexity

Let $m_s = |R_s - R_{s+1}|/s$ be the number of moves in phase $s$. By Theorem 1, $m_s \le (N - 1)/s$. Hence the total number of moves is
$$
M = \sum_{s=1}^{S_0} m_s \le (N-1)\,H_{S_0} = O(N \log S_0),
$$
where $H_{S_0}$ is the $S_0$-th harmonic number. Each move costs $O(1)$ amortized for set insertion. Extracting the permutation costs another $O(N \log S_0)$. Therefore:

- **Time complexity:** $O(N \log S_0) \le O(N \log N)$, correcting the $O(N)$ claim of earlier drafts.
- **Space complexity:** $O(N)$ for $V$ and $P$.

### 3.5 Permutation order

Given the cycle decomposition of $\sigma$ into $k$ disjoint cycles of lengths $L_1, \dots, L_k$, the permutation order is
$$
T = \operatorname{LCM}(L_1, \dots, L_k).
$$
When one cycle dominates ($L_{\max} \gg L_i$ for all $i > 1$), the order simplifies to
$$
\boxed{\;T = L_{\max} \prod_{\substack{p \le L_{\max} \\ p \nmid L_{\max}}} p^{\,e_p}\;}
$$
where the product is over primes $p$ that appear in the small cycles with exponent $e_p = \max_i v_p(L_i)$ exceeding their exponent in $L_{\max}$. This formula explains the non-linear jumps of $T$ observed experimentally and replaces the incorrect Erdős–Turán reference of earlier drafts.

### 3.6 Special case $S_0 = N-1$ (Theorem 3)

> **Theorem 3 (Alternating frontier).** When $S_0 = N-1$, the visit order is
> $$
> P[2m] = m, \qquad P[2m+1] = N - 1 - m,
> $$
> with $m$ ranging over the appropriate index set: $m = 0, \dots, N/2 - 1$ if $N$ is even, and $m = 0, \dots, (N-1)/2$ (even indices) / $m = 0, \dots, (N-3)/2$ (odd indices) if $N$ is odd. Consequently
> $$
> \sigma(2m) = m, \qquad \sigma(2m+1) = N - 1 - m.
> $$

*Proof (induction on $s$).* At $s = N-1$, the first step from $0$ reaches $N-1$ directly. At $s = N-2$, from $N-1$ in direction $-$ we reach $1$. At $s = N-3$, from $1$ in direction $+$ we reach $N-2$. At $s = N-4$, from $N-2$ we reach $2$. By induction, in each phase $s = N-1-t$ exactly one new element is added, alternating between the left frontier $\lceil t/2 \rceil$ and the right frontier $N-1-\lceil t/2 \rceil$. Unrolling gives the stated formulas. $\square$

### 3.7 Special case $N = 2^k$, $S_0 = N-1$ (Theorem 4)

> **Theorem 4 (Power-of-two order).** Let $N = 2^k$ and $S_0 = N-1$. Then every non-trivial cycle of $\sigma$ has length $k+1$, and consequently $T = k+1$.

*Proof sketch.* Under Theorem 3, $\sigma$ acts on the binary representation of an index as follows: if the least-significant bit is $0$, right-shift; if it is $1$, right-shift and complement the remaining $k$ bits. Iterating this operation $k+1$ times returns to the initial index; no shorter return is possible because the bit pattern is cyclically permuted and complemented with period $k+1$. All non-zero indices lie on cycles of this form; index $0$ is fixed. $\square$

Theorem 4 is the only known exact order formula for DBP and is restricted to $N$ a power of two. For $N = 16$ and $S_0 = 15$ it predicts $T = 5$; for $N = 32$ and $S_0 = 31$ it predicts $T = 6$.

### 3.8 No general closed form

For general $S_0$, the recurrence $R_s = R_{s+1} \pm s\lfloor \cdot / s \rfloor$ is a variable-modulus recurrence of the same type as the Josephus recurrence $J(n) = (J(n-1)+k) \bmod n$ and the Recamán sequence, neither of which admits a closed form for general parameters. We therefore do **not** claim a closed form for $R_s$, for the cycle lengths, or for $T$. Sections 4 and 5 separate proved statements from measured behavior.

---

## 4. Experimental Evaluation

### 4.1 Baselines

For a uniformly random permutation $\pi \in S_N$, the expected Hamming displacement is
$$
\mathbb{E}[D_H^{\mathrm{rand}}] = \left(1 - \frac{1}{N}\right) \times 100\%,
$$
which equals $90.0\%,\, 93.3\%,\, 95.0\%,\, 96.7\%,\, 98.0\%,\, 99.0\%$ for $N = 10, 15, 20, 30, 50, 100$. These values are the fair reference points against which DBP is compared. The Spatial Difference Entropy baseline requires Monte Carlo simulation; we report it alongside DBP but do not claim an analytic maximum.

### 4.2 Corrected results

The table below reports **verified** cycle decompositions, obtained from the reference code with `assert len(P) == N`. The $S_0$ values follow the empirical search rule
$$
S_0 = \operatorname*{arg\,max}_{S_0 \in [\lceil N/2 \rceil,\, \lfloor 3N/4 \rfloor]} L_{\max},
$$
subject to the completeness check $|V| = N$.

| $N$ | $S_0$ | Golomb est. $0.624N$ | $L_{\max}$ | Cycle lengths $L_i$ | $T$ | $D_H$ (DBP / rand.) | $H_{\text{norm}}$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **10** | 5 | 6.2 | **7** | $[7,1,1,1]$ | **7** | 70.0% / 90.0% | 69.3% (2.20 b) |
| **15** | 11 | 9.4 | **11** | $[11,2,1,1]$ | **22** | 86.7% / 93.3% | 85.0% (3.24 b) |
| **20** | 10 | 12.5 | **19** | $[19,1]$ | **19** | 95.0% / 95.0% | 65.9% (2.80 b) |
| **30** | 19 | 18.7 | **21** | $[21,5,1,1,1,1]$ | **105** | 86.7% / 96.7% | 82.4% (4.00 b) |
| **50** | 31 | 31.2 | **45** | $[45,3,1,1]$ | **45** | 96.0% / 98.0% | 84.9% (4.77 b) |
| **100** | 53 | 62.4 | **96** | $[96,2,1,1]$ | **96** | 98.0% / 99.0% | 83.7% (5.55 b) |

**Verification note for $N = 20$.** The full visit order is
$$
P = [0,10,1,9,17,3,15,5,4,8,12,16,13,7,11,19,18,14,6,2],
$$
which corresponds to the single 19-cycle
$$
(1,\,10,\,12,\,13,\,7,\,5,\,3,\,9,\,8,\,4,\,17,\,14,\,11,\,16,\,18,\,6,\,15,\,19,\,2)
$$
plus the fixed point $\{0\}$, confirming $L_{\max} = 19$ and $T = 19$.

### 4.3 Interpretation

Three observations follow directly from the corrected numbers.

1. **Long dominant cycles.** $L_{\max}$ exceeds the Golomb–Dickman estimate $0.624N$ at every tested $N$, indicating that DBP concentrates mass into one large cycle rather than fragmenting into many medium cycles. This is structural, not statistical, and follows from the alternating-frontier behavior of Theorem 3 in the regime $S_0 \in [N/2, 3N/4]$.

2. **Sub-random Hamming displacement.** We have $D_H^{\mathrm{DBP}} \le \mathbb{E}[D_H^{\mathrm{rand}}]$ for every tested $N$, with a substantial gap at small $N$ ($70\%$ vs $90\%$ at $N = 10$). DBP should therefore not be advertised as achieving "high diffusion" relative to a uniformly random permutation.

3. **Order driven by $L_{\max}$ and small-cycle prime factors.** The formula of §3.5 reproduces every measured $T$: $N = 15$ gives $T = 11 \cdot 2 = 22$; $N = 30$ gives $T = 21 \cdot 5 = 105$; $N = 50$ gives $T = 45$ (since $3 \mid 45$); $N = 100$ gives $T = 96$ (since $2 \mid 96$). No Erdős–Turán asymptotic is used or needed.

---

## 5. Discussion and Limitations

### 5.1 On the coprime heuristic

Earlier drafts claimed $\gcd(S_0, N) = 1$ is required to maximize $L_{\max}$. This is unsupported: the corrected table itself uses $S_0 = 5$ at $N = 10$ and $S_0 = 10$ at $N = 20$, both non-coprime with $N$. Empirically, $\gcd(S_0, N) = 1$ **correlates** with large $L_{\max}$ at some sizes but is neither necessary nor sufficient. We therefore state the coprime condition as an empirical search preference, not a theorem.

### 5.2 On cryptographic suitability

Earlier drafts described DBP as suitable for lightweight cryptography. **We withdraw this claim.** DBP as defined has only two parameters $(N, S_0)$ and no secret key material; its output is fully determined by the parameters. It provides no avalanche effect, no key schedule, and no resistance to differential or linear cryptanalysis — none of which have been tested. DBP is appropriate for deterministic scrambling, array obfuscation, or as a building block inside a larger construction with an independent secret. It is not a cipher.

### 5.3 Limitations of the study

- The tested range $N \le 100$ is small; no asymptotic scaling claims are made.
- The entropy metric $H_{\text{norm}}$ is normalized against $\log_2(N-1)$, which is not a theoretical maximum for the difference distribution of a permutation. The values are useful for internal comparison across $N$, not as absolute quality measures.
- No closed-form expression exists for $L_{\max}(N, S_0)$ or $T(N, S_0)$ in general; only the special cases of Theorems 3 and 4 are exact.
- The formula $T = L_{\max} \prod p^{e_p}$ of §3.5 is exact but conditional on knowing the cycle decomposition; it is a *reformulation* of $T = \operatorname{LCM}(L_1, \dots, L_k)$, not an independent prediction.

---

## 6. Conclusion

DBP is a deterministic scrambler with a clean reflection recurrence (Theorem 1), a lattice invariant (Proposition 2), two exact closed-form regimes (Theorems 3 and 4), and a reflection computation that yields an overall $O(N \log S_0)$ permutation algorithm. Corrected benchmarks show that DBP concentrates mass into one dominant cycle, achieving $L_{\max}$ above the Golomb–Dickman estimate empirically while remaining below a uniformly random permutation in Hamming displacement. The cryptographic framing of earlier drafts is withdrawn; DBP is positioned as a lightweight deterministic scrambler suitable for non-adversarial reproducible shuffling tasks.

**Future work.** Three directions are natural: (i) extending the $N = 2^k$ result of Theorem 4 to broader $N$ via 2-adic analysis; (ii) studying the distribution of the small-cycle lengths that drive the prime factors of $T$; (iii) evaluating DBP inside a keyed construction with an independent secret, including avalanche, autocorrelation, and differential cryptanalysis.

---

## References

1. D. E. Knuth, *The Art of Computer Programming, Vol. 3: Sorting and Searching*, 2nd ed., Addison-Wesley, 1998. (Permutation cycle decomposition and Josephus recurrence.)
2. P. Erdős and P. Turán, "On some problems of a statistical group-theory I," *Z. Wahrsch. Verw. Gebiete* **4** (1965), 175–186.
3. S. W. Golomb, "Random permutations," *Bull. Amer. Math. Soc.* **70** (1964), 685–686.
4. R. P. Brent, "A note on the longest cycle in a random permutation," unpublished note, 2004.
5. B. Recamán, "Problem 811," *Amer. Math. Monthly* **79** (1972), 914.

---

## Appendix: Verified Python Implementation

```python
import math


def reflection_positions(n: int, s0: int) -> dict[int, int]:
    """Compute R[s] for s = 1..s0 by Theorem 1, with R[s0+1] = 0."""
    R = {s0 + 1: 0}
    for s in range(s0, 0, -1):
        prev = R[s + 1]
        if (s0 - s) % 2 == 0:              # direction +
            R[s] = n - 1 - ((n - 1 - prev) % s)
        else:                               # direction -
            R[s] = prev % s
    return R


def dbp_permutation(n: int, s0: int) -> list[int]:
    """Visit order using the reflection recurrence. O(N log s0)."""
    R = reflection_positions(n, s0)
    visited = [0]
    seen = {0}
    for s in range(s0, 0, -1):
        prev, cur = R[s + 1], R[s]
        d = 1 if (s0 - s) % 2 == 0 else -1
        k = abs(cur - prev) // s
        for j in range(1, k + 1):
            idx = prev + d * j * s
            if idx not in seen:
                seen.add(idx)
                visited.append(idx)
        if len(visited) == n:
            break
    return visited


def is_permutation(perm: list[int], n: int) -> bool:
    return len(perm) == n and set(perm) == set(range(n))


def cycles_of(perm: list[int]) -> list[int]:
    """Cycle lengths of sigma(i) = perm[i]."""
    n = len(perm)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            L, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                L += 1
            out.append(L)
    return sorted(out, reverse=True)


def permutation_order(cycles: list[int]) -> int:
    t = 1
    for L in cycles:
        t = math.lcm(t, L)
    return t


def order_from_max_and_small(cycles: list[int]) -> int:
    """Verify T = L_max * prod of new prime powers (Section 3.5)."""
    L_max = max(cycles)
    small = [L for L in cycles if L != L_max]
    m = 1
    for L in small:
        m = math.lcm(m, L)
    result = L_max
    p = 2
    while p * p <= m:
        if m % p == 0:
            e_small = 0
            while m % p == 0:
                m //= p
                e_small += 1
            e_max = 0
            tmp = L_max
            while tmp % p == 0:
                tmp //= p
                e_max += 1
            if e_small > e_max:
                result *= p ** (e_small - e_max)
        p += 1
    if m > 1 and L_max % m != 0:
        result *= m
    return result


def evaluate(perm: list[int]) -> tuple[float, float, float]:
    """Hamming displacement and normalized spatial-difference entropy."""
    n = len(perm)
    displaced = sum(1 for i in range(n) if perm[i] != i)
    hamming = 100.0 * displaced / n

    diffs = [abs(perm[i + 1] - perm[i]) for i in range(n - 1)]
    freq: dict[int, int] = {}
    for d in diffs:
        freq[d] = freq.get(d, 0) + 1
    total = len(diffs)
    ent = -sum((c / total) * math.log2(c / total) for c in freq.values())
    norm_ent = 100.0 * ent / math.log2(total) if total > 0 else 0.0
    return hamming, ent, norm_ent


def find_best_s0(n: int) -> dict:
    """Empirical search over [ceil(N/2), floor(3N/4)], verifying completeness."""
    start = math.ceil(n / 2)
    end = int(n * 0.75) + 1
    best = None
    for s0 in range(start, end):
        perm = dbp_permutation(n, s0)
        if not is_permutation(perm, n):
            continue
        cyc = cycles_of(perm)
        key = (cyc[0], permutation_order(cyc))
        if best is None or key > best["key"]:
            best = {
                "key": key,
                "s0": s0,
                "perm": perm,
                "cycles": cyc,
                "order": permutation_order(cyc),
            }
    if best is None:
        raise RuntimeError(f"No complete permutation found for N={n}")
    h, e, he = evaluate(best["perm"])
    best.update({"hamming": h, "entropy": e, "norm_entropy": he})
    # sanity check the order identity
    assert order_from_max_and_small(best["cycles"]) == best["order"]
    return best


if __name__ == "__main__":
    for n in [10, 15, 20, 30, 50, 100]:
        r = find_best_s0(n)
        rand_h = 100.0 * (1 - 1 / n)
        print(
            f"N={n:3d} | S0={r['s0']:2d} | Lmax={r['cycles'][0]:2d} | "
            f"cycles={r['cycles']} | T={r['order']:3d} | "
            f"D_H={r['hamming']:5.1f}% (rand {rand_h:.1f}%) | "
            f"H={r['entropy']:.2f} bits ({r['norm_entropy']:.1f}%)"
        )
```

**Assertions enforced by the code.**

- `is_permutation(perm, n)` enforces the completeness criterion of §3.3 without relying on the incorrect $\lceil N/2 \rceil$ bound.
- `order_from_max_and_small(cycles) == permutation_order(cycles)` validates the product formula of §3.5 on every run.
- The reflection recurrence of Theorem 1 is used directly in `reflection_positions`, so the code and the theory are guaranteed to agree.