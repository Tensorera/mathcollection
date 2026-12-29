# GTM182 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 3.VIII · Look first

File: `chapters/ch04-integrating-factors-or-euler-multipliers-the-differential-equation.tex`

Before:

```latex
strongly monotone decreasing in $[0, \infty)$ and let
```

After:

```latex
strongly monotone decreasing in $(0, \infty)$ and let
```

Part (ii) assumes $G(0+)=H(0+)=-\infty$. This is impossible if $\bar g$ and $\bar h$ are continuous on the closed interval $[0,\infty)$; it needs the open interval, as in the Lotka–Volterra case $\bar g=c/x-d$.

## 4.VIIIe · Look first

File: `chapters/ch09-s04-implicit-first-order-differential-equations.tex`

Before:

```latex
\mathrm{(e)} x = y (y ^ {\prime} + 1 / y ^ {\prime}) + y ^ {5}.
```

After:

```latex
\mathrm{(e)} x = y (y ^ {\prime} + 1 / y ^ {\prime}) + y ^ {\prime 5}.
```

A prime is missing. With $y^5$ the equation is not of a type that the section can solve in parametric form (the equation for $y(p)$ becomes $p+5y^4+y(1-p^{-2})\dot p=0$ in both variables). With $y'^5$ it is d'Alembert's equation with $x$ and $y$ interchanged, like the example $y=x(y'+1/y')+y'^4$ just before.

## 10.XVII · Look first

File: `chapters/ch03-s12-the-case-n-2-consider-problem-1-for-y-y-1-y-2-i-e.tex`

Before:

```latex
between the straight lines $v = u$ and $v = 2u - 2$
```

After:

```latex
between the straight lines $v = u$ and $v = 2u - 1$
```

The line must pass through $P=(1,1)$. The hint uses $\bar v=2\bar u$ for $\bar u=u-1$, $\bar v=v-1$, which is $v=2u-1$. For $v=2u-2$ the sets $E_i'$ do not have the stated properties near $P$.

## 11.XI(e)–(j) · Look first

File: `chapters/ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex`

Before:

```latex
= \frac {1}{a} \int_ {0} ^ {\pi / 2} \frac {d u}{\sqrt {1 - k ^ {2} \sin^ {2} u}}
```

After:

```latex
= \frac {1}{\sqrt {a}} \int_ {0} ^ {\pi / 2} \frac {d u}{\sqrt {1 - k ^ {2} \sin^ {2} u}}
```

The substitution gives the factor $1/\sqrt a$. This also agrees with $V(0)=\pi/(2\sqrt a)$ stated a few lines later.

## 17.XIII · Look first

File: `chapters/ch11-stability-we-consider-the-homogeneous-linear-system-15-1.tex`

Before:

```latex
(a)

\[
x ^ {\prime} = 3 x + 6 y,
\]

(b)

\[
x ^ {\prime} = 8 x + y,
\]

\[
y ^ {\prime} = - 2 x - 3 y.
\]

\[
y ^ {\prime} = - 4 x + 4 y.
\]

(c)

\[
x ^ {\prime} = x - y + 2 z,\tag{d}
\]

\[
x ^ {\prime} = - x + y - z,
\]

\[
y ^ {\prime} = - x + y + 2 z,
\]

\[
z ^ {\prime} = x + y.
\]

\[
y ^ {\prime} = 2 x - y + 2 z,
\]

\[
z ^ {\prime} = 2 x + 2 y - z.
\]
```

After:

```latex
(a)

\[
x ^ {\prime} = 3 x + 6 y, \quad y ^ {\prime} = - 2 x - 3 y.
\]

(b)

\[
x ^ {\prime} = 8 x + y, \quad y ^ {\prime} = - 4 x + 4 y.
\]

(c)

\[
x ^ {\prime} = x - y + 2 z, \quad y ^ {\prime} = - x + y + 2 z, \quad z ^ {\prime} = x + y.
\]

(d)

\[
x ^ {\prime} = - x + y - z, \quad y ^ {\prime} = 2 x - y + 2 z, \quad z ^ {\prime} = 2 x + 2 y - z.
\]
```

The two printed columns were mixed line by line, so the equations of the systems (a)/(b) and (c)/(d) were interleaved. They are sorted into four systems by variables and end marks. The eigenvalues then come out as $\pm i\sqrt3$; $6,6$; $2,2,-2$; $1,-1,-3$, which supports this reading.

## 26.XXIV · Look first

File: `chapters/ch17-s02-supplement-ii-nonlinear-boundary-value-problems.tex`

Before:

```latex
$(x^{\alpha}u^{\prime})(0) = 1$, $u'(1) = 0$.
```

After:

```latex
$(x^{\alpha}u^{\prime})(0) = 1$, $u(1) = 0$.
```

With $u'(1)=0$ there is no solution: $Lu=1$ and $(x^\alpha u')(0)=1$ give $x^\alpha u'=1+x$, so $u'(1)=2$. With $u(1)=0$ the conditions are those of case $(\mathrm a_2)$, for which Green's function was just constructed.

## 27.XVI · Look first

File: `chapters/ch13-ex01-exercises-a-consider-the-eigenvalue-problem.tex`

Before:

```latex
= 0 \text {in} [ 1, \pi ], \quad u ^ {\prime} (1) = 0
```

After:

```latex
= 0 \text {in} [ 1, \mathrm{e} ^ {2 \pi} ], \quad u ^ {\prime} (1) = 0
```

The second boundary condition is given at $e^{2\pi}$, so this is the end point of the interval.

## 27.XX · Look first

File: `chapters/ch17-s02-the-eigenvalue-problem-let-y-be-the-solution-of-the-initial-value-problem.tex`

Before:

```latex
furthermore, the estimation (12) holds and $\lambda_0 > 0$.
```

After:

```latex
furthermore, the upper estimate $\lambda_n \leq C n^2$ in (12) holds and $\lambda_0 > 0$.
```

The lower estimate $\lambda_n\ge cn^2$ in (12) does not follow from $\int_0^b R/p\thinspace dx\lt \infty$. The solution gives an example ($p=x^2$, $R=x/\log^2x$) with $\lambda_n/n^2\to0$.

## 2.VII

File: `chapters/ch01-s02-the-linear-differential-equation-related-equations.tex`

Before:

```latex
$g, h \in C^{0}(J)$, $h \in C^{1}(J)$
```

After:

```latex
$g, k \in C^{0}(J)$, $h \in C^{1}(J)$
```

The function $k$ was missing from the assumptions and $h$ was named twice.

## 3.VIII

File: `chapters/ch04-integrating-factors-or-euler-multipliers-the-differential-equation.tex`

Before:

```latex
\dot {y} = - W (x, y) \bar {g} (y)\tag{17}
```

After:

```latex
\dot {y} = - W (x, y) \bar {g} (x)\tag{17}
```

The first integral in (i), $F=G(x)+H(y)$ with $G'=\bar g(x)$, and the zero $\bar g(x_0)=0$ need $\bar g$ as a function of $x$. With $\bar g(y)$, $F$ is not constant along solutions.

## 6.VIII

File: `chapters/ch02-s06-an-existence-and-uniqueness-theorem.tex`

Before:

```latex
that the Volterra integral equation”
```

After:

```latex
that the Volterra integral equation
```

Stray quotation mark.

## 10.XXIII

File: `chapters/ch03-s13-supplement-ii-differential-equations-in-the-sense-of-caratheodory.tex`

Before:

```latex
\langle\mathbf{y},(\mathbf{f}(x,\mathbf{y})\rangle
```

After:

```latex
\langle\mathbf{y},\mathbf{f}(x,\mathbf{y})\rangle
```

Unbalanced parenthesis in the inner product.

## 11.XI(e)–(j)

File: `chapters/ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex`

Before:

```latex
V (r) = \frac {1}{2 \sqrt {a _ {0}}} \int_ {0} ^ {r}
```

After:

```latex
V (r) = \frac {1}{2 \sqrt {a}} \int_ {0} ^ {r}
```

The constant of the pendulum equation in X.(d) is $a$. The letters $a_0$ and $a$ were mixed in this statement, while $a_1,a_2$ are coefficients of the series.

## 11.XI(e)–(j)

File: `chapters/ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex`

Before:

```latex
V (r) = \frac {\pi}{2 \sqrt {a _ {0}}} (1 + a _ {1} k ^ {2}
```

After:

```latex
V (r) = \frac {\pi}{2 \sqrt {a}} (1 + a _ {1} k ^ {2}
```

Same as above: the constant is $a$.

## 11.XVI.5

File: `chapters/ch15-s01-supplement-second-order-differential-inequalities.tex`

Before:

```latex
$J = [0, v]$, $\lambda > 0$
```

After:

```latex
$J = [0, b]$, $\lambda > 0$
```

Misread letter. The interval in Exercise XV and in the comparison theorem is $[0,b]$.

## 16.VIII

File: `chapters/ch05-s01-supplement-l-1-estimation-of-c-solutions.tex`

Before:

```latex
can be written in the form $A(\mathbf{y} - \mathbf{x})$ where
```

After:

```latex
can be written in the form $A(\mathbf{y} - \mathbf{z})$ where
```

The hint is about the two points $\mathbf y$ and $\mathbf z$; there is no $\mathbf x$.

## 27.XIX.1

File: `chapters/ch17-s02-the-eigenvalue-problem-let-y-be-the-solution-of-the-initial-value-problem.tex`

Before:

```latex
(x ^ {\alpha} w ^ {\prime}) ^ {\prime} \leq f (x, w), w ^ {\prime} (0) = 0
```

After:

```latex
(x ^ {\alpha} w ^ {\prime}) ^ {\prime} \leq x ^ {\alpha} f (x, w), w ^ {\prime} (0) = 0
```

The factor $x^\alpha$ of equation (20) was missing. A solution $u$ of (20) must be both a sub- and a superfunction.

## 27.XIX.1

File: `chapters/ch17-s02-the-eigenvalue-problem-let-y-be-the-solution-of-the-initial-value-problem.tex`

Before:

```latex
{(x ^ {\alpha} v ^ {\prime}) ^ {\prime}} \geq {f (x, v), v ^ {\prime} (0) = 0
```

After:

```latex
{(x ^ {\alpha} v ^ {\prime}) ^ {\prime}} \geq {x ^ {\alpha} f (x, v), v ^ {\prime} (0) = 0
```

Same as above.

## 27.XX

File: `chapters/ch17-s02-the-eigenvalue-problem-let-y-be-the-solution-of-the-initial-value-problem.tex`

Before:

```latex
\left(p u ^ {\prime}\right) ^ {\prime} (0) = 0, u (b) = 0 \text {with}
```

After:

```latex
\left(p u ^ {\prime}\right) (0) = 0, u (b) = 0 \text {with}
```

The boundary condition at $0$ is $(pu')(0)=0$, as in (a), (b), (c). There is no second derivative in it.

## 27.XXII

File: `chapters/ch17-s02-the-eigenvalue-problem-let-y-be-the-solution-of-the-initial-value-problem.tex`

Before:

```latex
An example is given in

\[
y ^ {\prime} = x ^ {2} + y ^ {2}, y (0) = \alpha .
\]

(c) A blow-up problem. Let $y_{\alpha}$ be the solution of the problem

(24)
```

After:

```latex
An example is given in (c).

(c) A blow-up problem. Let $y_{\alpha}$ be the solution of the problem

\[
y ^ {\prime} = x ^ {2} + y ^ {2}, y (0) = \alpha .\tag{24}
\]
```

The displayed equation (24) had been separated from its number and moved into the sentence before.
