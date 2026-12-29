# GTM270 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 3.4.3 · Look first

File: `chapters/ch03-s03-ex01-exercises.tex`

Before:

```latex
if and only if $W = C \cup A$ is an open neighborhood of $A$ having $A$ as a strong deformation retract.
```

After:

```latex
if and only if $W = C \cup A$ is an open neighborhood of $A$ having $A$ as a strong deformation retract by a homotopy that maps $C$ into $C$ at all times.
```

Without the last condition the "if" part is false: in the suspension of an acyclic complex with nontrivial fundamental group, the lower cone is a strong deformation retract of the whole space, but its boundary is not a deformation retract of the upper cone. Remark 3.2.8 in the text makes the same claim and was left as it is.

## 3.4.7 · Look first

File: `chapters/ch03-s03-ex01-exercises.tex`

Before:

```latex
\dots H _ {i} (X) \longrightarrow H _ {i} (Y) \longrightarrow H _ {i} \left(C _ {f}\right) \longrightarrow
```

After:

```latex
\dots \longrightarrow H _ {i} (X) \longrightarrow H _ {i} (Y) \longrightarrow \tilde {H} _ {i} \left(C _ {f}\right) \longrightarrow
```

The homology of $C_f$ must be reduced. For $X=Y=$ a point the sequence with $H_0(C_f)$ is not exact.

## 3.4.8 · Look first

File: `chapters/ch03-s03-ex01-exercises.tex`

Before:

```latex
Let X be a space and $x_{0}$ a point of X.
```

After:

```latex
Let X be a space and $x_{0}$ a closed point of X that is a strong deformation retract of an open neighborhood.
```

False for arbitrary points. For $X=\lbrace 0,1,\frac12,\frac13,\dots\rbrace$ and $x_0=0$ the reduced suspension is the Hawaiian earring, whose $H_1$ is uncountable, while $H_1(\Sigma X)$ is countable.

## 4.4.10 · Look first

File: `chapters/ch04-s03-ex01-exercises.tex`

Before:

```latex
if p and q are polynomials of degree m and n respectively, show that $\tilde{r}$ is a map of degree m - n.
```

After:

```latex
if p and q are relatively prime polynomials of degree m and n respectively, show that $\tilde{r}$ is a map of degree $\max(m, n)$.
```

For $r=1/z$ the map $\tilde r$ is a rotation of the sphere, of degree $1$ and not $-1$. The number $m-n$ is the local degree at infinity, not the degree.

## 4.4.14 · Look first

File: `chapters/ch04-s03-ex01-exercises.tex`

Before:

```latex
by mutually congruent polygons.
```

After:

```latex
by mutually congruent regular polygons with the same number of polygons meeting at each vertex.
```

The rhombic dodecahedron (congruent faces, not regular) and two tetrahedra glued along a face (congruent regular faces, different numbers at the vertices) satisfy the old definition and are not in the list.

## 4.4.16 · Look first

File: `chapters/ch04-s03-ex01-exercises.tex`

Before:

```latex
Suppose X and Y are CW-complexes. Show
```

After:

```latex
Suppose X and Y are CW-complexes, at least one of which is finite. Show
```

For two infinite complexes the product topology need not be the weak topology of the product cells (Dowker's example).

## 5.8.7 · Look first

File: `chapters/ch05-s07-ex01-exercises.tex`

Before:

```latex
Assume $A$ is nonempty.
```

After:

```latex
Assume $A$ is nonempty and closed and is a strong deformation retract of some neighborhood of $A$ in $X$.
```

This is the hypothesis of Theorem 3.2.9(2). Without it the formula fails, for example for $X=S^1$ and $A=S^1$ minus a point.

## 6.5.6 · Look first

File: `chapters/ch06-s04-ex01-exercises.tex`

Before:

```latex
Prove Corollary 6.2.31.
```

After:

```latex
Prove Corollary 6.2.31, with $H^{n}(M,\partial M;\mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$ if $M$ is not orientable.
```

The corollary as printed says that this group is $0$. That is false, for example $H^2(\mathbb RP^2;\mathbb Z)\cong\mathbb Z_2$. The corollary itself is in the text and was left as it is.

## 5.8.2

File: `chapters/ch05-s07-ex01-exercises.tex`

Before:

```latex
an element $\beta \in H_k(X, A)$
```

After:

```latex
an element $\beta \in H_k(Y, B)$
```

$i_\ast$ is defined on $H_k(Y,B)$. With $\beta\in H_k(X,A)$ the formula $\alpha=i_\ast (\beta)$ has no meaning.

## 5.8.8

File: `chapters/ch05-s07-ex01-exercises.tex`

Before:

```latex
Let F be a field. Describe
```

After:

```latex
Let F be a field and let $X$ and $Y$ be spaces of finite type. Describe
```

The Künneth formula for cohomology (Corollary 5.5.24) needs finite type. It fails, for example, for two infinite discrete spaces.

## 6.5.3

File: `chapters/ch06-s04-ex01-exercises.tex`

Before:

```latex
x and y are any two pairs of M,
```

After:

```latex
x and y are any two points of M,
```

Slip of words.

## 6.5.12

File: `chapters/ch06-s04-ex01-exercises.tex`

Before:

```latex
(b) If $M$ is oriented, show
```

After:

```latex
(b) If $M$ is connected and oriented, show
```

If $f$ exchanges two components with opposite orientations, $f$ reverses the orientation but $T_f$ is orientable.

## 6.5.15

File: `chapters/ch06-s04-ex01-exercises.tex`

Before:

```latex
Let $M$ be a compact connected $n$-dimensional manifold.
```

After:

```latex
Let $n \geq 1$ and let $M$ be a compact connected $n$-dimensional manifold.
```

For $n=0$ the sphere $S^0$ has two points and the claim is false.

## 6.5.16

File: `chapters/ch06-s04-ex01-exercises.tex`

Before:

```latex
f_{*}: H_{k}(M; \mathbb{Z}) \to H_{n}(N; \mathbb{Z})$ is onto
```

After:

```latex
f_{*}: H_{k}(M; \mathbb{Z}) \to H_{k}(N; \mathbb{Z})$ is onto
```

Wrong index: $f_\ast$ preserves the degree.
