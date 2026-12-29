# GTM214 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 2.2 · Look first

File: `chapters/ch02-s03-ex01-exercises.tex`

Before:

```latex
H(x,y) = 1$ for $x\in \partial B(0,1)$
```

After:

```latex
H(x,y) = \frac{1}{d\omega_{d}}$ for $x\in \partial B(0,1)$
```

By (ii), $\Delta_xH(\cdot,y)$ is the point mass at $y$, so the integral of the normal derivative over the unit sphere is 1. The sphere has area $d\omega_d$, where $\omega_d$ is the volume of the unit ball. So a constant normal derivative must equal $\frac1{d\omega_d}$.

## 3.11 · Look first

File: `chapters/ch03-s04-ex01-exercises.tex`

Before:

```latex
(a) $u > c$ for all $(x,t)\in \bar{\Omega}_T$
```

After:

```latex
(a) $u > c$ for all $(x,t)\in \bar{\Omega} \times [0,T)$
```

Nothing is assumed about the boundary values at $t=T$. There $u=c$ can occur as a limit.

## 3.11 · Look first

File: `chapters/ch03-s04-ex01-exercises.tex`

Before:

```latex
(b) If in addition $u(x,t) = u(x,0)$ for all $x\in \partial \Omega$ and all $t$, then $T < \infty$.
```

After:

```latex
(b) If in addition $u(x,t) = u(x,0)$ for all $x\in \partial \Omega$ and all $t$, and $c \geq \lambda_{1}$, the smallest Dirichlet eigenvalue of $\Omega$, then $T < \infty$.
```

Without a condition on $c$ the claim is false. In the unit ball of $\mathbb R^6$ the function $u=24(1+|x|^2)^{-2}$ is a solution that does not depend on $t$ and is greater than 5. The added condition makes the claim true, and the solution proves it.

## 4.2 · Look first

File: `chapters/ch04-s04-ex01-exercises.tex`

Before:

```latex
{\max_{\Omega_{h}} u \leq \max_{\Gamma_{h}} u.}
```

After:

```latex
{\max_{\Omega_{h}} u \leq \max_{\Gamma_{h}} \max(u,0).}
```

If $\sum_{\alpha=0}^{2d}b_\alpha\lt 0$, the printed inequality fails for negative functions, as in the continuous case with a coefficient $c\lt 0$. The solution contains an example. If the sum is 0, the printed inequality holds and is proved too.

## 4.3 · Look first

File: `chapters/ch04-s04-ex01-exercises.tex`

Before:

```latex
Show that if a solution of $Lu \geq 0$ assume its maximum at a point of $\Omega_h$, it has to be constant.
```

After:

```latex
Show that if a solution of $Lu \geq 0$ assumes a nonnegative maximum at a point of $\Omega_h$, it has to be constant.
```

The same sign condition as in Exercise 4.2 is needed when $\sum_{\alpha=0}^{2d}b_\alpha\lt 0$.

## 11.1 · Look first

File: `chapters/ch11-s06-ex01-exercises.tex`

Before:

```latex
Show that if two of the weak derivatives $D_{\alpha+\beta}u$, $D_{\alpha}D_{\beta}u$, $D_{\beta}D_{\alpha}u$ exist, then the third one also exists, and all three of them coincide.
```

After:

```latex
Suppose that the weak derivatives $D_{\alpha}u$ and $D_{\beta}u$ exist. Show that if one of the weak derivatives $D_{\alpha+\beta}u$, $D_{\alpha}D_{\beta}u$, $D_{\beta}D_{\alpha}u$ exists, then the other two also exist, and all three of them coincide.
```

For $u(x^1,x^2)=h(x^1)$ with $h$ not weakly differentiable, $D_{12}u=0$ and $D_1D_2u=0$ exist, but $D_1u$ and so $D_2D_1u$ do not. With the existence of $D_\alpha u$ and $D_\beta u$ one derivative of second type is enough.

## 13.3 · Look first

File: `chapters/ch13-s04-ex01-exercises.tex`

Before:

```latex
13.3. Let $u \in C^{k,\alpha}(\Omega)$ satisfy
```

After:

```latex
13.3. Let $u \in C^{2,\alpha}(\Omega)$ satisfy
```

For $k=1$ the second derivatives in $Lu$ would not be defined. Theorem 13.2.1, which has to be used, assumes $u\in C^{2,\alpha}(\Omega)$.

## 13.3 · Look first

File: `chapters/ch13-s04-ex01-exercises.tex`

Before:

```latex
{\left\| u \right\|_{C^{k + 2, \alpha} (\Omega)} \leq c
```

After:

```latex
{\left\| u \right\|_{C^{k + 2, \alpha} (\Omega_{0})} \leq c
```

An estimate up to the boundary is false without boundary conditions. Theorem 13.2.1 has $\Omega_0$ on the left side.

## 14.2 · Look first

File: `chapters/ch14-s04-ex01-exercises.tex`

Before:

```latex
\left(\int_{B (x_{0}, R} u^{p} \mathrm{d} x\right)^{1 / p}
```

After:

```latex
\left(\frac{1}{|B(x_{0},R)|}\int_{B (x_{0}, R)} u^{p} \mathrm{d} x\right)^{1 / p}
```

Lemma 14.1.4 and the text of the chapter use mean values. The sign for them was lost in the conversion. With ordinary integrals the limit does not exist or is 0. The missing parenthesis was added as well.

## 14.2 · Look first

File: `chapters/ch14-s04-ex01-exercises.tex`

Before:

```latex
\exp \left(\int_{B (x_{0}, R)} \log u (x) \mathrm{d} x\right)
```

After:

```latex
\exp \left(\frac{1}{|B(x_{0},R)|}\int_{B (x_{0}, R)} \log u (x) \mathrm{d} x\right)
```

The same loss of the sign for the mean value.

## 6.2 · Look first

File: `chapters/ch06-s05-ex01-exercises.tex`

Before:

```latex
F^{\alpha} (x, u) = 0
```

After:

```latex
F^{\alpha} (u) = 0
```

With $F$ depending on $x$ the claim is false. For one equation, $F=-Lu+(d\lambda_1+L)y_1(x)$ with a Neumann eigenfunction $y_1$ satisfies (6.3.29), and $u=y_1$ is a nonconstant solution.

## 10.3 · Look first

File: `chapters/ch10-s07-ex01-exercises.tex`

Before:

```latex
with a smooth function $F:\mathbb{R}^{d}\to\Omega$ satisfying an inequality of the form
```

After:

```latex
with a smooth function $F:\mathbb{R}^{d}\to\mathbb{R}$ satisfying $|DF(p)| \leq c_{3} |p| + c_{4}$ and an inequality of the form
```

$F$ is an integrand, so its values are real. The growth of the first derivatives has to be assumed: the bound on $F$ alone does not allow differentiation under the integral.

## 12.4 · Look first

File: `chapters/ch12-s04-ex01-exercises.tex`

Before:

```latex
for some $p < \frac{d+2}{d-2}$ if d > 2 or $p < \infty$ for d = 2.
```

After:

```latex
for some $p < \frac{d+2}{d-2}$ if d > 2 or $p < \infty$ for d = 2. Show that every weak solution $u \in W^{1,2}(\Omega)$ is contained in $W^{2,q}(\Omega_0)$ for all $q < \infty$ and $\Omega_0 \subset\subset \Omega$, and that $u$ is smooth if $F$ is smooth.
```

The printed exercise ends without a question. This is the regularity statement that the growth condition is made for.

## 4.1

File: `chapters/ch04-s04-ex01-exercises.tex`

Before:

```latex
be those points in $\mathbb{R}^3$ that are neighbors
```

After:

```latex
be those points in $\mathbb{R}_h^2$ that are neighbors
```

The grid is two-dimensional.

## 4.3

File: `chapters/ch04-s04-ex01-exercises.tex`

Before:

```latex
Under the assumptions of Sect. 4.2, assume in addition
```

After:

```latex
Under the assumptions of Exercise 4.2, assume in addition
```

The coefficients $b_\alpha$ occur in Exercise 4.2, and Sect. 4.2 treats the Perron method.
