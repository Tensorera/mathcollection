# GTM094 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 3.13 · Look first

File: `chapters/ch03-s65-ex01-exercises.tex`

Before:

```latex
Conclude that Example 3.3(h) is, up to isomorphism, the unique simply connected 2-dimensional non-abelian Lie group.
```

After:

```latex
Conclude that the identity component of Example 3.3(h) is, up to isomorphism, the unique simply connected 2-dimensional non-abelian Lie group.
```

The group in 3.3(h) is $\mathbb R^\ast \times\mathbb R$ as a manifold. It has two components, so it is not simply connected; its identity component is.

## 6.12 · Look first

File: `chapters/ch06-s250-ex01-exercises.tex`

Before:

```latex
be $n$-forms on a compact oriented manifold $M^n$ such that
```

After:

```latex
be $n$-forms on a compact connected oriented manifold $M^n$ such that
```

The book does not assume manifolds to be connected. On two disjoint spheres an $n$-form with integrals $1$ and $-1$ has total integral $0$ but is not exact.

## 6.20 · Look first

File: `chapters/ch06-s250-ex01-exercises.tex`

Before:

```latex
Then $\sigma \mapsto \{g_{ij}(\sigma)\}$ is a homomorphism of
```

After:

```latex
Then $\sigma \mapsto \{g_{ji}(\sigma)\}$ (the matrix with $g_{ji}(\sigma)$ in row $i$ and column $j$) is a homomorphism of
```

Since $(\sigma\tau)(f)=\tau(\sigma(f))$, the matrices $\lbrace g_{ij}\rbrace$ as defined multiply in the opposite order. Their transposes form a homomorphism, and only this is used in the last step.

## 6.22 · Look first

File: `chapters/ch06-s250-ex01-exercises.tex`

Before:

```latex
Let $\varphi_{n}$, for $n = 1, 2, 3, \ldots$, be a periodic $C^{\infty}$ function on the plane which agrees with $\log \log (1 / (r + (1/n)))$ for $0 \leq r \leq \frac{1}{2}$, where $r = \sqrt{x^2 + y^2}$. Show that there is no constant $c > 0$ such that
```

After:

```latex
Let $\varphi_{n}$, for $n = 2, 3, 4, \ldots$, be a periodic $C^{\infty}$ function on the plane which agrees with $\log \log (1 / \sqrt{r^2 + (1/n^2)})$ for $0 \leq r \leq \frac{1}{2}$, where $r = \sqrt{x^2 + y^2}$. Show that the $\varphi_n$ can be chosen so that there is no constant $c > 0$ such that
```

The original function has a conical point at $r=0$, so no $C^\infty$ function agrees with it, and for $n=1,2$ the double logarithm is not defined on the whole disc. The extension beyond $r=\frac12$ also has to be controlled, because a bad extension can make $\Vert \varphi_n\Vert _1$ large.

## 2.6

File: `chapters/ch02-s73-ex01-exercises.tex`

Before:

```latex
for t in $(- \varepsilon, \varepsilon)$, for a sufficiently small $\varepsilon$.
```

After:

```latex
for t in $[0, \varepsilon)$, for a sufficiently small $\varepsilon$.
```

$\beta(t)$ contains $\sqrt t$ and is defined only for $t\ge0$. The limit in (1) is then a one-sided limit.

## 2.15

File: `chapters/ch02-s73-ex01-exercises.tex`

Before:

```latex
15 Let $\xi \in V$. Prove that the composition
```

After:

```latex
15 Let $\xi \in V$, $\xi \neq 0$. Prove that the composition
```

For $\xi=0$ both maps are zero and the sequence is not exact.

## 3.7

File: `chapters/ch03-s65-ex01-exercises.tex`

Before:

```latex
where $a_*(\pi_1(Z, z_0)) \subset \pi_*(\pi_1(X, x_0))$
```

After:

```latex
where $\alpha_*(\pi_1(Z, z_0)) \subset \pi_*(\pi_1(X, x_0))$
```

The induced homomorphism belongs to the map $\alpha$, as in Theorem 3.23.

## 4.5

File: `chapters/ch04-s05-ex01-exercises.tex`

Before:

```latex
and let D be a regular domain in M.
```

After:

```latex
and let D be a compact regular domain in M.
```

Regular domains in 4.8 need not be compact, and then the integrals in Green's identities need not exist.

## 6.3

File: `chapters/ch06-s250-ex01-exercises.tex`

Before:

```latex
$k \geq [a/2] + 1$
```

After:

```latex
$k \geq [n/2] + 1$
```

The dimension is $n$; see 6.16(7).

## 6.11

File: `chapters/ch06-s250-ex01-exercises.tex`

Before:

```latex
A periodic distribution $l$ is a linear functional on $\mathcal{P}$
```

After:

```latex
A periodic distribution $l$ is a conjugate-linear functional on $\mathcal{P}$
```

With the Hermitian product of 6.15 the right side of (2) is conjugate linear in $\varphi$, so a linear functional cannot have the form (2) unless it is zero.

## 6.14

File: `chapters/ch06-s250-ex01-exercises.tex`

Before:

```latex
Let l be a linear functional on $C_{0}^{\infty}$
```

After:

```latex
Let l be a conjugate-linear functional on $C_{0}^{\infty}$
```

The same reason as in Exercise 11: $\langle u,t\rangle$ is conjugate linear in $t$.
