# GTM082 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 11.26 · Look first

File: `chapters/ch02-s16-euler-characteristic-and-the-hopf-index-theorem.tex`

Before:

```latex
\sigma_{P} = \operatorname{sgn} \det ((D f)_{P} - I).
```

After:

```latex
\sigma_{P} = \operatorname{sgn} \det (I - (D f)_{P}).
```

With the sign as it stood, part (c) contradicts the definition of L(f) for manifolds of odd dimension n, because the two expressions differ by the factor (-1)^n. Example: a constant map of the circle has L(f) = 1 (only H^0 contributes) and one fixed point, where det(0 - 1) = -1. With I - Df the formula holds in all dimensions and agrees with part (a).

## 6.46

File: `chapters/ch01-s10-ss01-the-global-angular-form-the-euler-class-and-the-thom-class.tex`

Before:

```latex
x \sim i (x), \quad \text{ for } \quad x \in \mathbb{R}^{n + 1}.
```

After:

```latex
x \sim i (x), \quad \text{ for } \quad x \in S^{n}.
```

The relation is used to form a quotient of the sphere, and the antipodal map i was defined on the sphere only.

## 18.15

File: `chapters/ch03-s21-the-transgression.tex`

Before:

```latex
Compute \(H^{*}(K(\mathbb{Z}_{2}, 2; \mathbb{Z}_{2})\) and \(H^{*}(K(\mathbb{Z}_{2}, 2; \mathbb{Z})\) up to dimension 6.
```

After:

```latex
Compute \(H^{*}(K(\mathbb{Z}_{2}, 2); \mathbb{Z}_{2})\) and \(H^{*}(K(\mathbb{Z}_{2}, 2); \mathbb{Z})\) up to dimension 6.
```

The closing parenthesis of the Eilenberg-MacLane space was missing in both groups, so that 2 and the coefficient group ran together. The next exercise has the correct form.
