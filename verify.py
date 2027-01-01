"""Code checks for 'Logarithmic Stability in Reciprocal Product Sums.pdf'.

Every number quoted in the corrected note is printed by this script.
Run: python3 verify.py
"""
import mpmath as mp

mp.mp.dps = 40


def R_from_B(B, k):
    return mp.log(B) / k


print("== 1. Natural numbers: exact B_k = 1/((k-1)(k-1)!), k>=2 ==")
paper_table = {
    "natural": {2: "0.0000", 3: "-0.6931", 5: "-1.6094", 10: "-2.3026"},
    "primes": {2: "0.5123", 3: "0.1245", 5: "-0.3876", 10: "-1.1459"},
    "fibonacci": {2: "0.3187", 3: "-0.0412", 5: "-0.6721", 10: "-1.3894"},
}
for k in (2, 3, 5, 10):
    B = 1 / ((k - 1) * mp.factorial(k - 1))
    print(f"k={k}: B={mp.nstr(B, 12)}  R={mp.nstr(R_from_B(B, k), 12)}"
          f"  paper table R={paper_table['natural'][k]}")

print()
print("== 2. Expansion (1) for natural numbers: error is Theta(k^-2), not O(k^-3) ==")
for k in (10, 100, 1000, 10000):
    exact = -(mp.log(k - 1) + mp.loggamma(k)) / k
    paper_approx = 1 - mp.log(k) - mp.log(2 * mp.pi * k) / (2 * k) + 1 / (12 * k**2)
    err = exact - paper_approx
    print(f"k={k}: exact={mp.nstr(exact, 15)} approx={mp.nstr(paper_approx, 15)}"
          f" error={mp.nstr(err, 6)} k^2*error={mp.nstr(k**2 * err, 8)}"
          f" (5/6={mp.nstr(mp.mpf(5)/6, 8)})")

print()
print("== 3. General asymptotic is false: a_n = n^2 (C=1, beta=2, gamma=0) ==")
print("Paper predicts R_k ~ 1 - ln k. Correct leading term: 2 - 2 ln k.")
for k in (10, 20, 50, 100):
    # term n is (Gamma(n)/Gamma(n+k))^2; tail beyond n=2000 is negligible here
    B = mp.fsum([(mp.gamma(n) / mp.gamma(n + k)) ** 2 for n in range(1, 2000)])
    print(f"k={k}: R={mp.nstr(R_from_B(B, k), 12)}"
          f"  paper 1-ln k={mp.nstr(1 - mp.log(k), 12)}"
          f"  corrected 2-2 ln k={mp.nstr(2 - 2 * mp.log(k), 12)}")

print()
print("== 4. a_n = sqrt(n) (beta=1/2): paper still predicts 1 - ln k ==")
for k in (10, 50, 100):
    B = mp.fsum([mp.sqrt(mp.gamma(n) / mp.gamma(n + k)) for n in range(1, 5000)])
    print(f"k={k}: R={mp.nstr(R_from_B(B, k), 12)}"
          f"  paper={mp.nstr(1 - mp.log(k), 12)}"
          f"  corrected leading 0.5-0.5 ln k={mp.nstr(mp.mpf('0.5') - mp.mpf('0.5') * mp.log(k), 12)}")

print()
print("== 5. B_k need not exist for strictly increasing a_n -> infinity ==")
for name, a in [("a_n=log(n+1), k=2", lambda n: mp.log(n + 1)),
                ("a_n=n^(1/4), k=2", lambda n: mp.power(n, mp.mpf(1) / 4))]:
    for N in (100, 10000, 1000000):
        s = mp.fsum([1 / (a(n) * a(n + 1)) for n in range(1, N + 1)])
        print(f"{name}: partial sum to N={N}: {mp.nstr(s, 10)} (keeps growing: diverges)")

print()
print("== 6. Linear closed form (Theorem 2) is correct for k>=2 ==")
for alpha, beta, k in [(1, 0, 3), (2, 3, 3), (mp.mpf('0.5'), mp.mpf('0.25'), 4), (3, 0, 2)]:
    formula = (1 / (alpha**k * (k - 1))
               * mp.gamma(beta / alpha + 1) / mp.gamma(beta / alpha + k))
    direct = mp.nsum(lambda n: 1 / mp.fprod([alpha * (n + i) + beta for i in range(k)]),
                     [1, mp.inf])
    print(f"alpha={alpha} beta={beta} k={k}: formula={mp.nstr(formula, 15)}"
          f" direct sum={mp.nstr(direct, 15)} diff={mp.nstr(abs(formula-direct), 3)}")
print("k=1 is excluded: the sum diverges like the harmonic series and the")
print("formula divides by k-1 = 0. The paper does not state k>=2.")

print()
print("== 7. Table: primes and Fibonacci recomputed directly ==")


def primes_upto(N):
    sieve = bytearray(b"\x01") * (N + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i, v in enumerate(sieve) if v]


ps = primes_upto(200000)
for k in (2, 3, 5, 10):
    B = mp.fsum([1 / mp.fprod(ps[n:n + k]) for n in range(10000)])
    print(f"primes k={k}: B={mp.nstr(B, 10)} R={mp.nstr(R_from_B(B, k), 10)}"
          f"  paper table R={paper_table['primes'][k]}")

for label, fib in [("Fibonacci 1,2,3,5,...", [1, 2]), ("Fibonacci 1,1,2,3,5,...", [1, 1])]:
    while len(fib) < 100:
        fib.append(fib[-1] + fib[-2])
    for k in (2, 3, 5, 10):
        B = mp.fsum([1 / mp.fprod(fib[n:n + k]) for n in range(60)])
        print(f"{label} k={k}: B={mp.nstr(B, 10)} R={mp.nstr(R_from_B(B, k), 10)}"
              f"  paper table R={paper_table['fibonacci'][k]}")

print()
print("== 8. Euler-Maclaurin tail formula as printed has the wrong sign ==")
print("Test f(x)=exp(-x), N=5, m=3 (Bernoulli B2=1/6, B4=-1/30, B6=1/42).")
N, m = 5, 3
f = lambda x: mp.e ** (-x)
# derivatives f^(2j-1)(N) = -exp(-N) for all j
true_tail = mp.fsum([f(n) for n in range(N + 1, 500)])
integral = mp.quad(f, [N, mp.inf])
bern = [mp.mpf(1) / 6, mp.mpf(-1) / 30, mp.mpf(1) / 42]
corr = mp.fsum([bern[j - 1] / mp.factorial(2 * j) * (-mp.e ** (-N)) for j in range(1, m + 1)])
paper_formula = integral + corr                 # as printed: + sum, no -f(N)/2
correct_formula = integral - f(N) / 2 - corr     # standard Euler-Maclaurin
print(f"true tail        = {mp.nstr(true_tail, 15)}")
print(f"paper formula    = {mp.nstr(paper_formula, 15)}  error {mp.nstr(abs(paper_formula-true_tail), 3)}")
print(f"correct formula  = {mp.nstr(correct_formula, 15)}  error {mp.nstr(abs(correct_formula-true_tail), 3)}")

print()
print("== 9. Fractional-linear remark: a_n=(2n+1)/(n+1) -> 2, terms do not -> 0 ==")
for n in (10, 100, 10000):
    a = lambda t: (2 * t + 1) / (t + 1)
    print(f"n={n}: a_n={mp.nstr(a(n), 10)}  k=2 term={mp.nstr(1/(a(n)*a(n+1)), 10)}"
          "  (tends to 1/4, so B_2 diverges; no Gamma closed form is at issue)")

print()
print("== 10. Overflow claim: B_k for naturals underflows, it does not overflow ==")
for k in (20, 100, 170):
    B = 1 / ((k - 1) * mp.factorial(k - 1))
    print(f"k={k}: B_k={mp.nstr(B, 6)}  R_k={mp.nstr(R_from_B(B, k), 10)}")
print("Direct factorial computation overflows double precision only near k=172;")
print("B_k itself is tiny (underflow), the opposite direction from the paper.")
