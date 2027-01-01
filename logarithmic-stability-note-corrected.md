# Product-Reciprocal Sums: A Corrected Note

This note replaces the claims of *Logarithmic Stability in Reciprocal
Product Sums* (8 pages) with what is actually true. Every number below
is reproduced by `verify.py` in the same folder. Nothing here is new:
the tools are the comparison and integral tests, telescoping sums,
Stirling's series, and Euler–Maclaurin summation, all standard.

## Definition, with the missing condition

For a positive sequence `a_n` and an integer `k >= 2`, define

    B_k = sum_{n>=1} 1 / (a_n a_{n+1} ... a_{n+k-1}),
    R_k = (ln B_k) / k,

**when the series converges**. Strictly increasing `a_n -> infinity`
does not guarantee convergence: for `a_n = log(n+1)` or `a_n = n^(1/4)`
and `k = 2` the series diverges (partial sums in `verify.py`, §5).
For `k = 1` and `a_n` growing at most linearly it also diverges.

`R_k` is just a rescaled logarithm. It avoids underflow of the tiny
number `B_k` (the original paper said "overflow", the wrong direction:
for the naturals `B_20 = 4.3e-19`, `B_100 = 1.1e-158`).

## What is correct in the original paper

1. **Naturals.** For `a_n = n`, `k >= 2`:
   `B_k = 1 / ((k-1)(k-1)!)`. (Telescoping.)
2. **Convergence boundary.** If `a_n ~ C n^(1/k) (log n)^gamma`
   (`C > 0`), then `B_k` converges if and only if `gamma > 1/k`,
   because the general term is `~ C^-k / (n (log n)^(k gamma))`.
   More generally, for `a_n ~ C n^beta (log n)^gamma (log log n)^delta`,
   convergence holds if and only if `(beta, gamma, delta)` is
   lexicographically greater than `(1/k, 1/k, 1/k)`.
3. **Linear sequences.** For `a_n = alpha n + beta`, `alpha > 0`,
   `beta >= 0`, and **`k >= 2`** (not stated in the paper; at `k = 1`
   the formula divides by zero and the sum diverges):

       B_k = 1 / (alpha^k (k-1)) * Gamma(beta/alpha + 1) / Gamma(beta/alpha + k).

   This is a standard telescoping sum. Verified numerically in
   `verify.py`, §6.

## What is false, with counterexamples

### The general asymptotic (the paper's central formula)

The paper claims that for `a_n ~ C n^beta (log n)^gamma`,

    R_k = 1 - ln(Ck) + O((ln k)/k),

independent of `beta` and `gamma`. This is false. The sum is dominated
by its first term for large `k`, giving the leading behaviour

    R_k = beta - ln C - beta ln k - gamma ln ln k + o(1).

Counterexample `a_n = n^2` (`C = 1`, `beta = 2`, `gamma = 0`), computed
directly (`verify.py`, §3):

| k   | true R_k | paper: 1 - ln k | corrected: 2 - 2 ln k |
|-----|----------|-----------------|-----------------------|
| 10  | -3.0200  | -1.3026         | -2.6052               |
| 100 | -7.2748  | -3.6052         | -7.2103               |

The same failure occurs for `a_n = sqrt(n)` (`beta = 1/2`): at
`k = 100`, true `R_k = -1.8176`, paper predicts `-3.6052`, corrected
leading term `-1.8026` (`verify.py`, §4). The paper's formula is the
`beta = 1, gamma = 0` case only, and even its stated `B_k` asymptotic
is internally inconsistent with its stated `R_k` asymptotic.

Consequently the claim that differences `Delta_k` "directly reflect
`beta` and `gamma`" is not established: `R_k` also depends on `C` and
on the first terms of the sequence, which dominate for large `k`.

### The refined expansion (1) has the wrong remainder

For the naturals the paper's expansion (1) has error `~ (5/6) k^-2`,
not `O(k^-3)` as claimed: at `k = 100` the error is `8.38e-5`
(the paper's own number) and `k^2 * error -> 5/6` (`verify.py`, §2).
The correct expansion is

    R_k = 1 - ln k - ln(2 pi k)/(2k) + 11/(12 k^2) + O(k^-3).

### The numerical table is wrong

Recomputed directly (`verify.py`, §1 and §7). Only the natural `k = 2`
entry agrees with the paper.

| k  | Natural true | Natural paper | Primes true | Primes paper | Fibonacci (1,2,...) true | Fibonacci paper |
|----|--------------|---------------|-------------|--------------|--------------------------|-----------------|
| 2  | 0.0000       | 0.0000        | -0.6002     | 0.5123       | -0.1282                  | 0.3187          |
| 3  | -0.4621      | -0.6931       | -1.0157     | 0.1245       | -0.5189                  | -0.0412         |
| 5  | -0.9129      | -1.6094       | -1.5139     | -0.3876      | -1.0798                  | -0.6721         |
| 10 | -1.4999      | -2.3026       | -2.2522     | -1.1459      | -2.3105                  | -1.3894         |

The paper's positive values for primes at `k = 2, 3` are impossible:
every prime `p_n > n`, so `B_k(primes) < B_k(naturals)` and
`R_k(primes) < R_k(naturals) <= 0`. The claim that decay for primes or
Fibonacci numbers is "slower, reflecting greater density" is backwards:
larger terms make `B_k` smaller.

### Euler–Maclaurin formula as printed

The printed tail formula has the wrong sign on the Bernoulli sum and
omits the `-f(N)/2` term. The standard formula, for a smooth decaying
`f`, is

    sum_{n>N} f(n) = integral_N^infty f(x) dx - f(N)/2
                     - sum_{j=1}^m B_{2j}/(2j)! f^(2j-1)(N) + R_m.

Tested on `f(x) = exp(-x)`, `N = 5`, `m = 3`: the paper's formula errs
by `2.3e-3`, the correct one by `5.4e-9` (`verify.py`, §8). Also,
`f(x) = 1 / prod a_{x+i}` is undefined for non-integer `x` for a general
sequence (primes, Fibonacci), and the performance example
`a_n = n log n` has `a_1 = 0`, so `B_k` is undefined as stated. The
adaptive algorithm's error control and `10^-15` claim are not proved.

### Fractional-linear remark

For `a_n = (alpha n + beta)/(gamma n + delta)` with `gamma != 0`,
`a_n` tends to the constant `alpha/gamma`, so the general term of
`B_k` does not tend to zero and `B_k` diverges. There is no
hypergeometric closed form to look for (`verify.py`, §9).

### Statistical framework

The Monte-Carlo procedure as written is not valid inference:
the noise model `a_n = C n^beta (log n)^gamma (1 + sigma eps_n)` with
normal `eps_n` produces negative and non-increasing "sequences" for
which `B_k` may not exist; the p-value `P(|R_sim| >= |R_obs|)` is not
centred under the null; how `C` and `sigma` are estimated, and how the
infinite sum is truncated on finite data, is unspecified; and
Benjamini–Hochberg is not `alpha_adj = alpha/m` (that is Bonferroni).
No statistical conclusion should be drawn from it.

## Honest summary

What survives is a definition, a standard convergence criterion, and a
standard telescoping closed form for linear sequences. The central
asymptotic, the numerical table, the summation formula as printed, and
the statistical claims do not survive checking. Score of the original
paper: **3/10** (correctness of the two standard theorems, minus the
false centrepiece, table, and inference claims; originality low).
This corrected note is kept local; nothing was uploaded or deleted.
