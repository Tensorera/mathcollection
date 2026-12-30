# GTM176 · Problem 9-1

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved

**No such polygons if $K\le0$.** Let $\gamma$ be a geodesic polygon with interior $\Omega$, positively oriented, with $k$ ordinary vertices. The edges are geodesics, so $\kappa_N=0$; flat vertices have exterior angle $0$, and there are no cusps. By the Gauss–Bonnet formula

```math
\sum_{i=1}^k\varepsilon_i=2\pi-\int_\Omega K\,dA\ge2\pi .
```

But $|\varepsilon_i|\lt \pi$, so for $k\le2$ the left side is less than $2\pi$ (and it is $0$ for $k=0$), a contradiction.

**Examples without the hypothesis.**

*$k=0$:* a great circle in $\mathbb S^2$, the boundary of an open hemisphere, whose closure lies in a coordinate disk (stereographic projection).

*$k=2$:* a lune in $\mathbb S^2$: two half great circles from $N$ to $S$ making the angle $\alpha\in(0,\pi)$.

*$k=1$:* take a sector of the plane with vertex $0$ and angle $\frac\pi2$, and glue its two edges by the rotation. We get a flat cone. The points at distance $1$ from the apex on the two edges are identified to one point $q$, and the straight chord between them, whose distance from the apex is $\frac{\sqrt2}2$, becomes a geodesic loop at $q$ which is a simple closed curve around the apex. Replace the cone by a smooth rotationally symmetric metric in the disk of radius $\frac12$ around the apex, e.g. $dr^2+a(r)^2d\theta^2$, $\theta\in\mathbb R/2\pi$, with $a(r)=r$ near $0$ and $a(r)=\frac r4$ for $r\ge\frac12$, after shifting $r$ by a constant (round off the tip of the cone as a surface of revolution). The loop is not affected. It is a geodesic polygon with one vertex; the interior angle is $\frac\pi4+\frac\pi4=\frac\pi2$, so it is an ordinary vertex. $\blacksquare$
