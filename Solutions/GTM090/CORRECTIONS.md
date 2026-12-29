# GTM090 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## 7.4 · Look first

File: `chapters/ch02-s07-ex01-exercises.tex`

Before:

```latex
$a + Q \neq aff Q$
```

After:

```latex
$a + Q \not\subset \operatorname{aff} Q$
```

With $\ne$ the condition would hold almost always, also when $a+Q$ lies in $\mathop{\mathrm{aff}}Q$, where the result need not be a prism. The equivalence with the second definition needs $\not\subset$.

## 10.5 · Look first

File: `chapters/ch02-s10-ex01-exercises.tex`

Before:

```latex
Show that any bipyramid has prisms as well as non-prisms as duals.
```

After:

```latex
Show that any $d$-bipyramid, where $d \geq 2$, has prisms as well as non-prisms as duals.
```

For $d=1$ every polytope is a segment, and a segment is a prism. So there are no non-prisms.

## 13.3 · Look first

File: `chapters/ch02-s13-ex01-exercises.tex`

Before:

```latex
then not every vertex-figure of $P$ is equivalent to a cyclic polytope.
```

After:

```latex
then not every vertex-figure of $P$ is equivalent to a cyclic polytope of type $C(n - 1, d - 1)$.
```

False for $d=3$ without the type: the vertex-figures are polygons, and every polygon is equivalent to a cyclic polytope of type $C(k,2)$.

## 1.3

File: `chapters/ch01-s01-ex01-exercises.tex`

Before:

```latex
$A \notin H$
```

After:

```latex
$A \not\subset H$
```

$A$ and $H$ are sets of points, so inclusion is meant.

## 13.2

File: `chapters/ch02-s13-ex01-exercises.tex`

Before:

```latex
where $d$ is even,
```

After:

```latex
where $d \geq 4$ is even,
```

Type $C(n,d)$ is defined only for $d\ge2$, so $C(n-1,d-1)$ needs $d\ge3$.
