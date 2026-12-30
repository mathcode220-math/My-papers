# A Note on the Prime Parity Count Function

## Definition

Let $p_a$ be the $a$-th prime. Define $f(a)$ as the number of primes $p_b$ with $b \le a$ such that the remainder of $p_a$ upon division by $p_b$ is odd.

## An exact formula

For an odd prime $p_b$, write $p_a = q p_b + r$ with $0 \le r < p_b$. Since $p_a$ and $p_b$ are both odd, $r$ is odd if and only if $q$ is even. The case $q = 2m$ with $m \ge 1$ means

$$\frac{p_a}{2m+1} < p_b \le \frac{p_a}{2m}.$$

The prime $2$ always contributes $1$, since $p_a$ is odd. The intervals below may also contain $2$; this happens exactly when $p_a \equiv 1 \pmod 4$, and we write $\delta(a) = 1$ in that case and $\delta(a) = 0$ otherwise, to subtract the double count. Hence, for $a \ge 2$,

$$f(a) = 1 - \delta(a) + \sum_{m \ge 1} \left( \pi\!\left(\frac{p_a}{2m}\right) - \pi\!\left(\frac{p_a}{2m+1}\right) \right),$$

where $\pi$ is the prime-counting function and the sum is finite, since the terms vanish once $p_a/(2m) < 3$.

This identity was verified by direct computation against brute-force counting for all $a \le 500$, and at $a = 100000$, where $f(100000) = 31957$. It is a direct rewriting of the count, not a closed form in a strong sense, and no claim of novelty is made: a search of OEIS and the literature on 2026-12-30 did not find the sequence, which does not prove it is new.

## The correct asymptotic

$$ \frac{f(a)}{a} \longrightarrow 1 - \ln 2 \approx 0.30685. $$

Proof sketch. Fix $M$. For each fixed $m \le M$, the prime number theorem gives $\pi(p_a/k) \sim a/k$ for each fixed $k$, so the intervals with $m \le M$ contribute

$$a \sum_{m=1}^{M} \left( \frac{1}{2m} - \frac{1}{2m+1} \right) + o(a).$$

All remaining intervals lie below $p_a/(2M+2)$, so their total count is at most $\pi(p_a/(2M+2)) \sim a/(2M)$. Letting $M$ grow, and using $\sum_{m \ge 1} (1/(2m) - 1/(2m+1)) = 1/2 - 1/3 + 1/4 - \cdots = 1 - \ln 2$, gives the constant. The correction $1 - \delta(a)$ is at most $1$ in absolute value and does not affect the limit.

Consequently the average of $f$ up to $A$ is asymptotic to $(1-\ln 2)A/2 \approx 0.1534A$. Numerically, $f(a)/a$ equals $0.33$ at $a = 100$, $0.327$ at $a = 1000$, $0.3233$ at $a = 10000$, and $0.31957$ at $a = 100000$, decreasing slowly toward $0.30685$.

## Correction to the earlier version

An earlier version of this note claimed $f(a) \sim a/4$. That is incorrect: it assumed half of the primes up to $p_a/2$ satisfy the condition, but the first intervals carry more weight than the later ones, which changes the constant from $1/4$ to $1 - \ln 2$. Claims connecting $\delta(a)$ to Dirichlet's theorem, and connections to the Riemann hypothesis, Goldbach's conjecture, and the Liouville function, were removed, as no evidence for them was given. A claimed computation cost of $O(p_a / \log p_a)$ was also removed, since the sum as written has about $p_a$ terms.
