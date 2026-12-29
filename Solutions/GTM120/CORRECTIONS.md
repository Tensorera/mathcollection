# GTM120 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 1.4 · Look first

File: `chapters/ch01-s08-ex01-exercises.tex`

Before:

```latex
is a Banach space with the norm defined in Section 1.1.
```

After:

```latex
is a Banach space with the norm defined in Section 1.1 if $k = 0$ or if any two points $x, y \in \Omega$ can be joined in $\Omega$ by an arc of length at most $C|x - y|$, with $C$ independent of $x$ and $y$.
```

The norm of Section 1.1 controls only the Hölder constants of the derivatives of order k, but the space requires Hölder continuity of all derivatives of order up to k. For general open sets the space is not complete for k >= 1; the solution gives an example. For convex sets and Lipschitz domains the added condition holds.

## 1.12 · Look first

File: `chapters/ch01-s08-ex01-exercises.tex`

Before:

```latex
is dense in the Lorentz space $L(p,q)$.
```

After:

```latex
is dense in the Lorentz space $L(p,q)$, $1 < p < \infty$, $1 \leq q < \infty$.
```

For q = infinity the statement is false: |x|^(-n/p) is in L(p, infinity) and has a positive distance from all simple functions. For p = 1, q < infinity the space of Definition 1.8.6 contains only 0.

## 1.16 · Look first

File: `chapters/ch01-s08-ex01-exercises.tex`

Before:

```latex
(b) Now prove that Lipschitz functions also remain invariant under rearrangement.
```

After:

```latex
(b) Now prove that Lipschitz functions also remain invariant under rearrangement. Here and in (c) and (d) $f^*$ is identified with the function $x \mapsto f^*(\alpha(n)|x|^n)$ on $R^n$, cf. Section 1.8.
```

As a function of t on (0, infinity) f^* is in general not Lipschitz for n >= 2: for f(x) = (1 - |x|)^+ it is 1 - (t/alpha(n))^(1/n). Part (c), with W^{1,p}(R^n), also needs a function on R^n. Section 1.8 introduces the radial function.

## 2.3 · Look first

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
If $\Omega$ is a domain having the extension property, then
```

After:

```latex
If $\Omega$ is a bounded domain having the extension property, then
```

For unbounded domains, for example R^n, translations of one function show that the imbedding is not compact. Theorem 2.5.1 also assumes a bounded domain.

## 2.3 · Look first

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
is a compact imbedding if $mp < n$, $1 \leq q \leq np / (n - mp)$ and $m$ a non-negative integer.
```

After:

```latex
is a compact imbedding if $mp < n$, $1 \leq q < np / (n - mp)$, $k$ a non-negative integer and $m$ a positive integer.
```

At the critical exponent q = np/(n - mp) the imbedding is continuous but not compact (concentrating functions), and for m = 0 there is no compactness. Theorem 2.5.1 has the strict inequality.

## 2.5 · Look first

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
$R_{\alpha,p}(E) = 0$ if and only if $B_{\alpha,p}(E) = 0$ for every set $E \subset R^n$.
```

After:

```latex
if $\alpha p < n$, then $R_{\alpha,p}(E) = 0$ if and only if $B_{\alpha,p}(E) = 0$ for every set $E \subset R^n$.
```

For alpha p >= n every bounded set has Riesz capacity zero, because there are functions in L^p with infinite Riesz potential, but balls have positive Bessel capacity.

## 2.13 · Look first

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
\left(\log \frac {1}{| x |}\right) ^ {- \alpha (1 + \epsilon) / n} & | x | \leq 1 \\ 0 & | x | > 1
```

After:

```latex
\left(\log \frac {1}{| x |}\right) ^ {- \alpha (1 + \epsilon) / n} & | x | \leq 1 / 2 \\ 0 & | x | > 1 / 2
```

With the cut-off at |x| = 1 the logarithm vanishes there and f^p behaves like (1 - |x|)^(-1-epsilon), so f is not in L^p. Any radius below 1 works.

## 2.18 · Look first

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
Show that $C^{0,1}(\Omega) = W^{1,\infty}(\Omega)$ whenever $\Omega$ is a domain in $R^n$.
```

After:

```latex
Show that $W^{1,\infty}(\Omega)$ consists of the bounded functions in $C^{0,1}(\overline{\Omega})$ whenever $\Omega$ is a convex domain in $R^n$.
```

For general domains the statement is false: the polar angle on a slit annulus is in W^{1,infinity} but not Lipschitz. Unbounded Lipschitz functions are not in L^infinity. For non-convex domains one gets the bounded, locally Lipschitz functions with bounded gradient.

## 3.2 · Look first

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
For example, if it is assumed that $p < n - 1$, then
```

After:

```latex
For example, if it is assumed that $p > n - 1$, then
```

The projection argument needs sets of B_{1,p} capacity zero to have H^1 measure zero, that is, n - p < 1. For p < n - 1 there are counterexamples. Exercise 3.10 uses this exercise with p > n - 1, and the last sentence has p > n - k.

## 3.10 · Look first

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
Set $A = \cup_{i=1}^{\infty} E_{t_{i}}$ and note
```

After:

```latex
Set $A = \cup_{i=1}^{\infty} t_{i} E_{t_{i}}$ and note
```

All sets E_{t_i} are contained in [1/2, 1], so 0 is not a point of density of their union. The relevant values of the scale are t_i r with r in E_{t_i}, see Step 4.

## 3.13 · Look first

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
| B \cap R \cap \{(x _ {0} + h, y _ {0} + k)
```

After:

```latex
| E \cap R \cap \{(x _ {0} + h, y _ {0} + k)
```

The points constructed in Step 5 are in E ∩ R, not necessarily in B, and the measure of B ∩ R need not be large for a point of B.

## 4.8 · Look first

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
\| f \| _ {s} ^ {(\alpha - | k |) / s}
```

After:

```latex
\| f \| _ {s} ^ {(\alpha - | k |) / \alpha}
```

The exponents |k|/alpha and (alpha - |k|)/alpha must add up to 1, as one sees by replacing f by a multiple.

## 4.8 · Look first

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
$1/r = |k|/\alpha p + (1 - |k|)/s$
```

After:

```latex
$1/r = |k|/\alpha p + (1 - |k|/\alpha)/s$
```

This is the relation 1/r = (1 - epsilon)/p + epsilon/s with epsilon = 1 - |k|/alpha, and it is forced by dilations.

## 4.9 · Look first

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
Suppose $v \in L^{p'}(\Omega)$, $n \neq 0$, $p > 1$.
```

After:

```latex
Suppose $v \in L^{p'}(\Omega)$, $\int_{\Omega} v dx \neq 0$, $p > 1$.
```

"n ≠ 0" makes no sense. The condition v ≠ 0 would not be enough: if v has integral 0, then u = 1 satisfies the hypothesis and violates the inequality. Theorem 4.2.1 needs T(1) ≠ 0.

## 4.10 · Look first

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
Let $v \in L^{p'}(\partial\Omega)$, $v \neq 0$. Prove
```

After:

```latex
Let $\Omega$ be connected and $v \in L^{p'}(\partial\Omega)$, $\int_{\partial\Omega} v dH^{n} \neq 0$. Prove
```

As in Exercise 4.9: for v with integral 0 the function u = 1 is a counterexample. For a domain that is not connected locally constant functions are counterexamples.

## 5.4 · Look first

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
$u : X \to R^{n}$ is a Lipschitz map, then for any $E \subset X$ and all integers $0 \leq k \leq n$
```

After:

```latex
$u : X \to R^{k}$ is a Lipschitz map, $0 \leq k \leq n$, then for any $E \subset X$
```

The integration is with respect to H^k over the target space and the fibres are measured with H^{n-k}. This is the co-area situation only for maps into R^k.

## 5.4 · Look first

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
\int_ {R ^ {n}} ^ {*} H ^ {n - k} (E \cap u ^ {- 1} (y)) d H ^ {k} (y) \leq 2 ^ {n} \frac {\alpha (n - k) \alpha (n)}{\alpha (n)} L ^ {k} H ^ {n} (E).
```

After:

```latex
\int_ {R ^ {k}} ^ {*} H ^ {n - k} (E \cap u ^ {- 1} (y)) d H ^ {k} (y) \leq 2 ^ {n} \frac {\alpha (n - k) \alpha (k)}{\alpha (n)} L ^ {k} H ^ {n} (E).
```

The factor alpha(k) comes from the measure of the images u(E_{i,s}) in R^k. As printed alpha(n) would cancel.

## 5.6 · Look first

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
& = - \int_ {\partial \Omega \cap \partial^ {*} A _ {t}} \nu_ {i} (x, A _ {t}) d H ^ {n - 1} (x) \\ & \quad (\text {since} D _ {i} \chi_ {A _ {t}} (R ^ {n}) = 0) \\ & = - \int_ {\partial \Omega \cap \partial^ {*} A _ {t}} \nu_ {i} (x, \Omega) d H ^ {n - 1} (x) \\ & = - \int_ {A _ {t} \cap \partial^ {*} \Omega} \nu_ {i} (x, \Omega) d H ^ {n - 1} (x) \\ & = D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}).
```

After:

```latex
& = \int_ {\partial \Omega \cap \partial^ {*} A _ {t}} \nu_ {i} (x, A _ {t}) d H ^ {n - 1} (x) \\ & \quad (\text {since} D _ {i} \chi_ {A _ {t}} (R ^ {n}) = 0) \\ & = \int_ {\partial \Omega \cap \partial^ {*} A _ {t}} \nu_ {i} (x, \Omega) d H ^ {n - 1} (x) \\ & = \int_ {\partial^ {*} A _ {t} \cap \partial^ {*} \Omega} \nu_ {i} (x, \Omega) d H ^ {n - 1} (x) \\ & = - D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}).
```

As the total measure of R^n is 0, the parts in Omega and on its boundary have opposite signs. With the exterior normal, D_i chi_Omega is minus the integral of nu_i. The set A_t is contained in the open set Omega and does not meet the boundary; its boundary is meant.

## 5.6 · Look first

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
& \quad = \int_ {- \infty} ^ {+ \infty} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t \\ & \quad = \int_ {- \infty} ^ {0} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t + \int_ {0} ^ {+ \infty} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t \\ & \quad = \int_ {0} ^ {+ \infty} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t - \int_ {- \infty} ^ {0} D _ {i} \chi_ {\Omega} (\partial^ {*} \Omega - \partial^ {*} A _ {t}) d t
```

After:

```latex
& \quad = - \int_ {- \infty} ^ {+ \infty} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t \\ & \quad = - \int_ {- \infty} ^ {0} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t - \int_ {0} ^ {+ \infty} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t \\ & \quad = - \int_ {0} ^ {+ \infty} D _ {i} \chi_ {\Omega} (\partial^ {*} A _ {t}) d t + \int_ {- \infty} ^ {0} D _ {i} \chi_ {\Omega} (\partial^ {*} \Omega - \partial^ {*} A _ {t}) d t
```

Follows from the corrected sign in the previous display.

## 5.6 · Look first

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
{= \int_ {0} ^ {\infty} D _ {i} \chi_ {\Omega} (\{x: u ^ {*} \geq t \}) d t - \int_ {- \infty} ^ {0} D _ {i} \chi_ {\Omega} (\{x: u ^ {*} \leq t \}) d t} \\ & {= \int_ {\partial \Omega} u ^ {*} d D _ {i} \chi_ {\Omega}} \\
```

After:

```latex
{= - \int_ {0} ^ {\infty} D _ {i} \chi_ {\Omega} (\{x: u ^ {*} \geq t \}) d t + \int_ {- \infty} ^ {0} D _ {i} \chi_ {\Omega} (\{x: u ^ {*} \leq t \}) d t} \\ & {= - \int_ {\partial \Omega} u ^ {*} d D _ {i} \chi_ {\Omega}} \\
```

Follows from the corrected signs. The last line, the integral of u^* nu_i, is then consistent with D_i chi_Omega = - nu_i H^{n-1}.

## 1.3

File: `chapters/ch01-s08-ex01-exercises.tex`

Before:

```latex
Let $\varphi: [0, \infty] \to [0, \infty]$ be a monotonic function which is absolutely continuous on every closed interval of finite length.
```

After:

```latex
Let $\varphi: [0, \infty] \to [0, \infty]$ be a non-decreasing function with $\varphi(0) = 0$ and $\varphi(\infty) = \lim_{t \to \infty} \varphi(t)$ which is absolutely continuous on every closed interval of finite length.
```

The formula fails for the monotonic function phi = 1 (the right side is 0) and for every non-increasing non-constant phi (the right side is negative). It needs phi(0) = 0, as in the case phi(t) = t^p of Lemma 1.5.1.

## 1.6

File: `chapters/ch01-s08-ex01-exercises.tex`

Before:

```latex
then $T * \varphi \in C_0^\infty(R^n)$ and
```

After:

```latex
then $T * \varphi \in C^\infty(R^n)$ and
```

For T = 1 the convolution is the constant integral of phi, so it need not have compact support. The text around (1.7.1) also says "of class C^infinity".

## 1.7

File: `chapters/ch01-s08-ex01-exercises.tex`

Before:

```latex
L (p, q) \subset L (p, q) \subset L (p, r)
```

After:

```latex
L (p, 1) \subset L (p, q) \subset L (p, r)
```

The first inclusion is an equality as printed and cannot be strict. With 1 < q the first space has to be L(p,1).

## 2.4

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
B _ {\alpha , p} (E) = \inf _ {f} \left\{\int_ {x \in E} g _ {\alpha} * f (x) \right\} ^ {- p} \\ = \left\{\sup _ {f} \int_ {x \in E} g _ {\alpha} * f (x) \right\} ^ {- p}
```

After:

```latex
B _ {\alpha , p} (E) = \inf _ {f} \left\{\inf_ {x \in E} g _ {\alpha} * f (x) \right\} ^ {- p} \\ = \left\{\sup _ {f} \inf_ {x \in E} g _ {\alpha} * f (x) \right\} ^ {- p}
```

The exercise is the proof of (2.6.9), which has the infimum over x in E. "inf" was read as an integral sign.

## 2.4

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
and $\| f \|_{p} \geq 1$.
```

After:

```latex
and $\| f \|_{p} \leq 1$.
```

(2.6.9) has the norm at most 1. With norm at least 1 the supremum is infinite.

## 2.9

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
Show that for each compact set $K \subset R^n$,
```

After:

```latex
Show that, if $n > 1$, for each compact set $K \subset R^n$,
```

For n = 1 and non-empty K the infimum is 2.

## 2.14

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
\int_ {A _ {1}} M d x
```

After:

```latex
\int_ {A _ {1}} M f d x
```

The function f is missing in the integral of the maximal function Mf.

## 2.15

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
Here is one that shows that $B_{1,p}(K) = 0$ if $H^{n - p} < \infty$, $1 < p < n$.
```

After:

```latex
Here is one that shows that $B_{1,p}(K) = 0$ if $K$ is compact and $H^{n - p}(K) < \infty$, $1 < p < n$.
```

The argument K of the Hausdorff measure is missing. Steps 1 and 2 use that K is compact.

## 2.15

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
There exists $C = C(n, k)$ such that
```

After:

```latex
There exists $C = C(n, p, K)$ such that
```

There is no k in this exercise. The constant depends on n, p and on the Hausdorff measure of K, but not on U.

## 2.15

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
\gamma_ {1, p} (K) \leq \int_ {R ^ {n}} | D v _ {j} | ^ {p} d x
```

After:

```latex
\gamma_ {1, p} (K) \leq \| v _ {j} \| _ {1, p} ^ {p}
```

In Exercise 2.8 gamma is defined with the full norm of W^{1,p}, so the integral of the gradient alone does not bound it. Step 6 gives strong convergence to 0 in the full norm.

## 2.16

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
\overline {{{v}}} (x, r) = \int_ {B (x, r)} v (y) d y.
```

After:

```latex
\overline {{{v}}} (x, r) = \oint_ {B (x, r)} v (y) d y.
```

The mean value is meant. The plain integral tends to 0 as r tends to 0, contrary to the statement before it.

## 2.19

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
_ {q} \leq \delta^ {- n / p} \| f \| _ {p}
```

After:

```latex
_ {q} \leq C \delta^ {- n / p} \| f \| _ {p}
```

The constant C of the inequality above is missing.

## 3.2

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
It follows from Theorem 2.16.6 (or Exercise 2.16)
```

After:

```latex
It follows from Theorem 2.6.16 (or Exercise 2.16)
```

There is no Theorem 2.16.6. The relation between capacity and Hausdorff measure is Theorem 2.6.16.

## 3.6

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
\lim _ {r \rightarrow 0} \int_ {B (x _ {0}, r)} | u (x) - u (x _ {0}) | d x = 0\tag{*}
```

After:

```latex
\lim _ {r \rightarrow 0} \oint_ {B (x _ {0}, r)} | u (x) - u (x _ {0}) | d x = 0\tag{*}
```

The mean value is meant, as in Exercise 3.1 and Theorem 3.3.3. With the plain integral (*) is trivial for every x_0.

## 3.9

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
\frac {| u (x) - u (x _ {0}) - L (x - x _ {0})}{| x - x _ {0} |} \geq \varepsilon
```

After:

```latex
\frac {| u (x) - u (x _ {0}) - L (x - x _ {0}) |}{| x - x _ {0} |} \geq \varepsilon
```

The closing absolute value bar is missing.

## 3.10

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
where C is a cube centered at $x_{0}$. Since
```

After:

```latex
where C is the cube with side length 2 centered at 0. Since
```

The variable z runs over the cube and the function is evaluated at x_0 + tz, so the cube must be centered at the origin. The side length 2 agrees with K_r for r = 1.

## 3.10

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
STEP 1. For each $x_0$ and each cube $C$ with $x_0$ as center, observe that
```

After:

```latex
STEP 1. For each $x_0$, observe that
```

Same reason as for the definition of the cube C above.

## 3.13

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
$E$ is closed and that $u$ is its partial derivatives are continuous on $E$.
```

After:

```latex
$E$ is closed and that $u$ and its partial derivatives are continuous on $E$.
```

Misprint: "is" for "and".

## 3.13

File: `chapters/ch03-s11-ex01-exercises.tex`

Before:

```latex
\Delta_ {1} (x, y; h) <   \tau h, (x + h, y) \in E
```

After:

```latex
\Delta_ {1} (x, y; h) \leq \tau | h |, (x + h, y) \in E
```

h may be negative, and Step 5 uses the inequality with |h| and with equality allowed.

## 4.2

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
\frac {(D _ {1} f , \dots , D _ {n} , f , 1)}{\sqrt {1 + | D f | ^ {2}}}
```

After:

```latex
\frac {(- D _ {1} f , \dots , - D _ {n} f , 1)}{\sqrt {1 + | D f | ^ {2}}}
```

The normal to the graph of f has the components -D_i f, and a comma separates D_n from f.

## 4.2

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
appeal to the Gauss–Green theorem (see Theorem 5.8.7)
```

After:

```latex
appeal to the Gauss–Green theorem (see Theorem 5.8.2)
```

There is no Theorem 5.8.7. The Gauss-Green theorem is 5.8.2.

## 4.4

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
where $R_{1}$ is the Riesz kernel
```

After:

```latex
where $I_{1}$ is the Riesz kernel
```

The formula contains I_1. R is the notation for the Riesz capacity.

## 4.5

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
defined in terms of the Bessel kernel $g_{1}$ by $J(f) = g_{1} * f$ is an isometry.
```

After:

```latex
defined in terms of the Bessel kernel $g_{1}$ by $J(f) = g_{1} * f$ is an isomorphism.
```

Theorem 2.6.1 gives equivalence of the norms, not equality.

## 4.8

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
\left| D ^ {k} f (x) \right| \leq I _ {\alpha - k} (g) (x).
```

After:

```latex
\left| D ^ {k} f (x) \right| \leq C I _ {\alpha - | k |} (g) (x).
```

k is a multi-index, so the order of the potential is alpha - |k|, and differentiation of the kernel gives a constant.

## 4.10

File: `chapters/ch04-s09-ex01-exercises.tex`

Before:

```latex
$\int_{\partial \Omega} u^{*} v^{*} dH^{n} = 0$
```

After:

```latex
$\int_{\partial \Omega} u^{*} v dH^{n} = 0$
```

v is a function on the boundary and has no trace.

## 5.4

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
(\mathrm{diam} E _ {i, s}) ^ {n - k} \chi (\overline {{u (E)}}, y).
```

After:

```latex
(\mathrm{diam} E _ {i, s}) ^ {n - k} \chi (\overline {{u (E _ {i, s})}}, y).
```

Step 2 is applied to the sets A = E_{i,s}, and Step 3 uses these sets.

## 5.4

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
\int_ {R ^ {n}} ^ {*} H ^ {n - k} (E \cap u ^ {- 1} (y)) d H ^ {n} (y) \leq \frac {\alpha (n - k)}{2 ^ {n - k}}
```

After:

```latex
\int_ {R ^ {k}} ^ {*} H ^ {n - k} (E \cap u ^ {- 1} (y)) d H ^ {k} (y) \leq \frac {\alpha (n - k)}{2 ^ {n - k}}
```

Target space R^k and measure H^k, as in the statement.

## 5.4

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
\cdot \int_ {R ^ {n}} \chi (\overline {{u (E _ {i , s})}}, y) d H ^ {n} (y).
```

After:

```latex
\cdot \int_ {R ^ {k}} \chi (\overline {{u (E _ {i , s})}}, y) d H ^ {k} (y).
```

Target space R^k and measure H^k, as in the statement.

## 5.4

File: `chapters/ch05-s14-ex01-exercises.tex`

Before:

```latex
\int_ {R ^ {n}} \chi (\overline {{u (E _ {i , s})}}, y) d H ^ {n} (y) = H ^ {n} (u (E _ {i, s})) \leq \alpha (n) [ \operatorname{diam} u (E _ {i, s}) ] ^ {n}.
```

After:

```latex
\int_ {R ^ {k}} \chi (\overline {{u (E _ {i , s})}}, y) d H ^ {k} (y) = H ^ {k} (\overline{u (E _ {i, s})}) \leq \alpha (k) [ \operatorname{diam} u (E _ {i, s}) ] ^ {k}.
```

Target space R^k. The sum over i then contains diam^{n-k} diam^k = diam^n, as Step 1 requires.
