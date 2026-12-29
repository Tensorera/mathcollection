# GTM051 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 3.9.2 · Look first

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
then the \(u^{1}\)-parameter curves lie on circles of radius \(1/\kappa_{1}\).
```

After:

```latex
then the \(u^{1}\)-parameter curves lie on spheres of radius \(1/|\kappa_{1}|\).
```

The curves are circles, but their radius is smaller than $1/|\kappa_1|$ unless $\kappa_1$ is constant. They do lie on spheres of that radius, which also fits the next sentence of the text. See the solution for the exact radius.

## 3.9.3 · Look first

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
satisfying \(\kappa_1 = c\kappa_2\).
```

After:

```latex
satisfying \(\kappa_2 = c\kappa_1^{3}\).
```

For this ellipsoid the ratio $\kappa_1/\kappa_2=(a^2\sin^2u+b^2\cos^2u)/a^2$ is not constant unless $a=b$. The relation that holds is $\kappa_2=(a^4/b^2)\kappa_1^3$.

## 3.9.3 · Look first

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
\noindent iii) A W-surface is not a canal surface if and only if its caustic surfaces consist of asymptotic curves.
```

After:

```latex
\noindent iii) A surface which is not a canal surface is a W-surface if and only if the asymptotic curves on its two caustic surfaces correspond to one another.
```

The printed sentence has no sensible meaning: caustic surfaces do not consist of asymptotic curves. The replacement is the classical theorem on the two caustic surfaces of a $W$-surface, uses the same terms, and is proved in the solution.

## 5.7.5 · Look first

File: `chapters/ch05-ex01-exercises-and-some-further-results.tex`

Before:

```latex
\(ds^{2} = \operatorname{grad} \psi(v) dv^{2} + \operatorname{grad} \psi(w) dw^{2}\)
```

After:

```latex
\(ds^{2} = \frac{1}{16}((\operatorname{grad} \psi(v))^{2} dv^{2} + (\operatorname{grad} \psi(w))^{2} dw^{2})\)
```

The gradients are vectors, so their squares must appear. With $\mathop{\mathrm{grad}}\psi(v)=2(x/(c-v),y/(b-v),z/(a-v))$ as defined in (3.7.3), $F_v=-\frac14\mathop{\mathrm{grad}}\psi(v)$, which gives the factor $\frac1{16}$.

## 5.7.5 · Look first

File: `chapters/ch05-ex01-exercises-and-some-further-results.tex`

Before:

```latex
A curve \(c(t) = (u(t), v(t))\) with \(\dot{u}(t) \neq 0\) is
```

After:

```latex
A curve \(c(t) = (u(t), v(t))\) with \(\dot{u}(t) \neq 0\), \(\dot{v}(t) \neq 0\) is
```

Along a curve $v=v_0$ the function $\Phi=B(v_0)$ is constant, but that curve is in general not a geodesic.

## 6.8.12 · Look first

File: `chapters/ch06-ex01-exercises-and-some-further-results.tex`

Before:

```latex
(ii) Let \(M\) be a surface in \(\mathbb{R}^n\) with \(M \subset \{x \in \mathbb{R}^n | |x| \leq \rho\}\).
```

After:

```latex
(ii) Let \(M\) be a surface in \(\mathbb{R}^3\) with \(M \subset \{x \in \mathbb{R}^3 | |x| \leq \rho\}\).
```

Normal curvature with a sign is defined in this book for surfaces in $\mathbb R^3$, and (iii) is false in $\mathbb R^n$ for $n\ge4$. A counterexample is in the solution.

## 4.5.1 · Look first

File: `chapters/ch04-s05-examples-and-exercises.tex`

Before:

```latex
such that \(r(0)\cos \theta_0 = r(u_{+}) = r(u_{-})\).
```

After:

```latex
such that \(r(0)\cos \theta_0 = r(u_{+}) = r(u_{-})\), with \(r(u) > r(u_{\pm})\) for \(u_{-} < u < u_{+}\) and \(r'(u_{\pm}) \neq 0\).
```

Part (i) (d) needs this. If $r'(u_+)=0$, the parallel circle $u=u_+$ is itself a geodesic by part (ii), and another geodesic cannot be tangent to it. The geodesic then only approaches the circle.

## 4.5.2 · Look first

File: `chapters/ch04-s05-examples-and-exercises.tex`

Before:

```latex
must be smoothly closed curves of length \(2\pi q\).
```

After:

```latex
must be smoothly closed curves of length \(2\pi p\).
```

The equator has length $2\pi a=2\pi p/q$. Nearby closed geodesics wind $q$ times around the axis, so their length is $q\cdot2\pi p/q=2\pi p$.

## 1.6.3

File: `chapters/ch01-ex01-exercises.tex`

Before:

```latex
\det (\dot{c} (t) , \ddot{c} (t) , \vec{c} (t))
```

After:

```latex
\det (\dot{c} (t) , \ddot{c} (t) , \dddot{c} (t))
```

The torsion needs the third derivative of $c$. The symbol $\vec c$ is a misread triple dot.

## 3.9.1

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
k(u) = \int_0^u \sqrt{1 - a^2}\sin^2 t dt
```

After:

```latex
k(u) = \int_0^u \sqrt{1 - a^2\sin^2 t}\, dt
```

From $h=a\cos u$ and $h'^2+k'^2=1$ we get $k'=\sqrt{1-a^2\sin^2u}$. The root was closed too early.

## 3.9.3

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
there exists a function \(\varphi\colon U\to\mathbb{R}\)
```

After:

```latex
there exists a function \(\varphi\colon \mathbb{R}^{2}\to\mathbb{R}\)
```

$\varphi$ is evaluated at the pair $(\kappa_1(u),\kappa_2(u))$, so its domain is in $\mathbb R^2$ and is not the parameter domain $U$.

## 3.9.6

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
Therefore \((\partial\sqrt{g^{\epsilon}}/\partial\epsilon)|_{\epsilon=0} = -2aH\).
```

After:

```latex
Therefore \((\partial\sqrt{g^{\epsilon}}/\partial\epsilon)|_{\epsilon=0} = -2aH\sqrt{g}\).
```

$\sqrt{g(1-4\epsilon aH)}=\sqrt g\thinspace (1-2\epsilon aH+\dots)$, so the factor $\sqrt g$ was missing.

## 3.9.7

File: `chapters/ch03-ex01-exercises-and-some-further-results.tex`

Before:

```latex
Prove that the catenoid is the only surface of revolution which is also a minimal surface.
```

After:

```latex
Prove that the catenoid is the only nonplanar surface of revolution which is also a minimal surface.
```

A plane perpendicular to the axis is a surface of revolution with $H=0$.

## 5.7.3

File: `chapters/ch05-ex01-exercises-and-some-further-results.tex`

Before:

```latex
is a change of variables between isothermal coordinate systems (a conformal mapping).
```

After:

```latex
is an orientation-preserving change of variables between isothermal coordinate systems (a conformal mapping).
```

The map $(v^1,v^2)\mapsto(v^1,-v^2)$ is a change between isothermal coordinates and does not satisfy the Cauchy–Riemann equations.

## 5.7.3

File: `chapters/ch05-ex01-exercises-and-some-further-results.tex`

Before:

```latex
from an open set in the complex plane \(C = u^{1} + i u^{2}\) into the complex plane \(C = v^{1} + i v^{2}\).
```

After:

```latex
from an open set in the complex plane \(C = v^{1} + i v^{2}\) into the complex plane \(C = u^{1} + i u^{2}\).
```

$\phi$ was defined as the map $(v^1,v^2)\mapsto(u^1,u^2)$, so it goes from the $v$-plane to the $u$-plane.

## 5.7.4

File: `chapters/ch05-ex01-exercises-and-some-further-results.tex`

Before:

```latex
\(F(v^{2} + iv^{2})\colon \mathbb{C} \to \mathbb{C}^{3}\)
```

After:

```latex
\(F(v^{1} + iv^{2})\colon \mathbb{C} \to \mathbb{C}^{3}\)
```

The complex variable is $v^1+iv^2$.

## 5.7.4

File: `chapters/ch05-ex01-exercises-and-some-further-results.tex`

Before:

```latex
The Cauchy–Riemann equation simply that \(F' = f_{v^{1}} - f_{v^{2}} - if_{v^{2}} \neq 0\), \(F'^{2} = 0\).
```

After:

```latex
The Cauchy–Riemann equations imply that \(F' = f_{v^{1}} - if_{v^{2}} \neq 0\), \(F'^{2} = 0\).
```

For $f=\mathop{\mathrm{Re}}F$ the Cauchy–Riemann equations give $F'=f_{v^1}-if_{v^2}$. The extra term was a duplicated fragment, and "simply" a misread "imply".

## 6.8.2

File: `chapters/ch06-ex01-exercises-and-some-further-results.tex`

Before:

```latex
with \(Y(0) = Y^*(0)\) and
```

After:

```latex
with \(Y(0) = 0\), \(Y^*(0) = 0\) and
```

The two vectors belong to different surfaces. The comparison lemma (6.5.5) needs both initial values to be zero.

## 6.8.10

File: `chapters/ch06-ex01-exercises-and-some-further-results.tex`

Before:

```latex
The map \(c_{R}(t) \mapsto t(X)X \in \mathbf{T}_{p}M\) is continuous.
```

After:

```latex
The map \(X \mapsto t(X)X \in \mathbf{T}_{p}M\) is continuous.
```

The map is defined on unit vectors $X\in S_p^1M$. The symbol $c_R(t)$ is not defined.

## 6.8.12

File: `chapters/ch06-ex01-exercises-and-some-further-results.tex`

Before:

```latex
Show: \(K(p) \geq 1 / \rho^2\).
```

After:

```latex
Show: \(K(p_0) \geq 1 / \rho^2\).
```

The estimate holds at the point $p_0$ that lies on the sphere of radius $\rho$, not at every point of $M$.

## 4.5.1

File: `chapters/ch04-s05-examples-and-exercises.tex`

Before:

```latex
\(u = \text{constant for} u_{-} \leq u \leq u_{+}\)
```

After:

```latex
\(u = \text{constant}\) for \(u_{-} < u < u_{+}\)
```

Misplaced text in the formula. The two extreme circles are touched, not crossed, as (d) says.
