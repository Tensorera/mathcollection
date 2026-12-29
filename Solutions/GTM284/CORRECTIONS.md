# GTM284 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 4.1 · Look first

File: `chapters/ch04-s04-ex01-exercises.tex`

Before:

```latex
(S - z) ^ {- 1} (S - T) (T - z) ^ {- 1}
```

After:

```latex
(S - z) ^ {- 1} (T - S) (T - z) ^ {- 1}
```

The sign was wrong: $(S-z)^{-1}[(T-z)-(S-z)](T-z)^{-1}=(S-z)^{-1}-(T-z)^{-1}$. Example: $S=1$, $T=2$, $z=0$ gives $\frac12$ on the left and $-\frac12$ with the printed order. The same formula in the text of Section 4.2 (after Corollary 4.12) was left alone.

## 4.2 · Look first

File: `chapters/ch04-s04-ex01-exercises.tex`

Before:

```latex
= n! (T - z) ^ {- n}.
```

After:

```latex
= n! (T - z) ^ {- n - 1}.
```

For $n=1$ the derivative of $(T-z)^{-1}$ is $(T-z)^{-2}$, as for numbers.

## 5.9 · Look first

File: `chapters/ch05-s04-ex01-exercises.tex`

Before:

```latex
if and only if there exists an infinite-dimensional subspace $W \subset \mathcal{D}(A)$ such that
```

After:

```latex
if and only if there exist $\delta \in (0, \varepsilon)$ and an infinite-dimensional subspace $W \subset \mathcal{D}(A)$ such that
```

The printed equivalence is false. For $A=\varepsilon I$ and $\lambda=0$ the inequality with $\varepsilon$ holds on the whole space, but $\sigma_{ess}(A)=\lbrace \varepsilon\rbrace$ does not meet the open interval. A strictly smaller constant is needed.

## 5.9 · Look first

File: `chapters/ch05-s04-ex01-exercises.tex`

Before:

```latex
\| (A - \lambda) w \| \leq \varepsilon \| w \|
```

After:

```latex
\| (A - \lambda) w \| \leq \delta \| w \|
```

Second part of the same correction.

## 6.3 · Look first

File: `chapters/ch06-s07-ex01-exercises.tex`

Before:

```latex
Estimate $\beta_1 - \lambda_1$ in terms of the operator norms of $Q$ acting on $L^2(\Omega)$ and $H_0^1(\Omega)$.
```

After:

```latex
Let $\psi_1$ be the normalized eigenfunction for $\lambda_1$, and assume that $\| Q\psi_1 \| < 1$. Estimate $\beta_1 - \lambda_1$ in terms of the norms of $Q\psi_1$ in $L^2(\Omega)$ and $H_0^1(\Omega)$.
```

$Q$ is an orthogonal projection in $L^2$, so its operator norm there is always 1 and gives no information. The natural estimate uses the norms of $Q\psi_1$.

## 6.4 · Look first

File: `chapters/ch06-s07-ex01-exercises.tex`

Before:

```latex
satisfy $a_{ij} = a_{ji}$ for all $i,j$.
```

After:

```latex
are bounded and satisfy $a_{ij} = a_{ji}$ for all $i,j$.
```

$\Omega$ is not assumed bounded in (a). Without a bound on the coefficients the quadratic form need not be finite on $H_0^1(\Omega)$, and the argument with this domain breaks down. For bounded $\Omega$ the bound is automatic.

## 7.4 · Look first

File: `chapters/ch07-s06-ex01-exercises.tex`

Before:

```latex
and assume that $V \leq 0$.
```

After:

```latex
and assume that $V \leq 0$ and $V \not\equiv 0$.
```

For $V=0$ part (c) is false: $-\Delta$ has no eigenvalue.

## 7.4 · Look first

File: `chapters/ch07-s06-ex01-exercises.tex`

Before:

```latex
the number of eigenvalues of $H$ is equal to
```

After:

```latex
the number of negative eigenvalues of $H$ is equal to
```

In dimension 3 the number 0 can also be an eigenvalue of $H$, for special potentials, and the argument does not count it.

## 7.4 · Look first

File: `chapters/ch07-s06-ex01-exercises.tex`

Before:

```latex
\leq \| B (\lambda) \| _ {\mathrm{HS}} ^ {2}
```

After:

```latex
\leq \| B (0) \| _ {\mathrm{HS}} ^ {2}
```

The integral on the right is the Hilbert–Schmidt norm of $B(0)$, the operator of part (d).

## 9.6 · Look first

File: `chapters/ch09-s08-ex01-exercises.tex`

Before:

```latex
\left[ 1 + \frac {S (x)}{6 n} \varepsilon^ {2}
```

After:

```latex
\left[ 1 - \frac {S (x)}{6 n} \varepsilon^ {2}
```

The sign was wrong. On the unit sphere in $\mathbb R^3$ ($n=2$, $S=2$) a circle of radius $\varepsilon$ has length $2\pi\sin\varepsilon=2\pi\varepsilon(1-\frac{\varepsilon^2}6+\cdots)$. The result $a_1=\frac16\int S$ also needs the minus sign.

## 3.1

File: `chapters/ch03-s05-ex01-exercises.tex`

Before:

```latex
\mathcal{D}(T):=\{\bar{f}\in C^{\infty}[0,1]:f(0)=f(1)\}
```

After:

```latex
\mathcal{D}(T):=\{f\in C^{\infty}[0,1]:f(0)=f(1)\}
```

A stray bar over $f$.

## 5.2

File: `chapters/ch05-s04-ex01-exercises.tex`

Before:

```latex
(b) Prove that if the spectrum of $A$ is purely discrete
```

After:

```latex
(b) Prove that the spectrum of $A$ is purely discrete
```

Grammar: "if ... if and only if".

## 6.6

File: `chapters/ch06-s07-ex01-exercises.tex`

Before:

```latex
by exploiting the positivity of $(\Delta - 1)^{2}$.]
```

After:

```latex
by exploiting the positivity of $(\Delta + 1)^{2}$.]
```

$\Vert (\Delta+1)u\Vert ^2=\Vert \Delta u\Vert ^2-2\Vert \nabla u\Vert ^2+\Vert u\Vert ^2\ge0$ bounds the gradient. With $\Delta-1$ the sign of the middle term is wrong and there is no information.

## 7.4

File: `chapters/ch07-s06-ex01-exercises.tex`

Before:

```latex
if and only if 1 is and eigenvalue
```

After:

```latex
if and only if 1 is an eigenvalue
```

Misprint.

## 7.5

File: `chapters/ch07-s06-ex01-exercises.tex`

Before:

```latex
$(x, y) \subset \mathbb{R}^{3} \times \mathbb{R}^{3}$
```

After:

```latex
$(x, y) \in \mathbb{R}^{3} \times \mathbb{R}^{3}$
```

A point is an element, not a subset.

## 8.1

File: `chapters/ch08-s05-ex01-exercises.tex`

Before:

```latex
For $\sigma \neq \pi \mathbb{Z} / \ell$
```

After:

```latex
For $\sigma \notin \pi \mathbb{Z} / \ell$
```

The right side is a set.

## 9.3

File: `chapters/ch09-s08-ex01-exercises.tex`

Before:

```latex
for some c > 0.
```

After:

```latex
for all c > 0.
```

Homogeneity must hold for every $c\gt 0$. For a single $c$ (for example $c=1$) it says nothing.
