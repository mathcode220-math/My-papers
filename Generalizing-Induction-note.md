# Induction, Folds, and Invariants: A Short Note

*Revised 2026 from an early draft that claimed a generalization of
mathematical induction. That claim is withdrawn: the equation below
does not generalize induction. What remains is a correct, classical
characterization, stated honestly.*

## The equation

Let `f : A -> B`, `g : B x B -> B`, and `F` a function on nonempty
lists over `B`. Define the accumulation `x(1) = f(x1)` and
`x(k) = g(x(k-1), f(xk))`. Consider the condition

```
F[f(x1), f(x2), ..., f(x_{n+1})] = F[x(n+1)]
```

for all `n >= 1` and all inputs.

## Characterization theorem

`F` satisfies the condition if and only if there is a function `h`
with `F = h . foldl1 g . map f`.

Proof: take `h(y) = F[y]`. The right side is `h(x(n+1))`, which gives
one direction; the converse is direct substitution. For example, with
`g = +` the sum satisfies the condition, while list length does not:
`length[a,b] = 2` but `length[a+b] = 1`.

## Relation to induction

This is the classical fold (`foldl1` after `map f`), known since the
early algebra-of-programming literature (Meijer, Fokkinga and Paterson
1991; Bird and de Moor 1997; Hutton 1999). Induction is used to prove
properties of folds, via invariants: to show `P` of the accumulated
value, prove `P(y1)` and `P(a) => P(g(a,b))`, then conclude by ordinary
induction. The fold does not generalize induction, does not unify
structural induction (trees need branching constructors), and does not
by itself automate inductive proofs.
