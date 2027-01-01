# Unnumbered investigation, Chapter VII §5, line 20

[Source and graph construction](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch07-s05-spreads.tex#L12-L25) · [Kernel definition](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch07-s02-algebraic-definitions-and-basic-properties.tex#L84-L90)

**Status:** Solved

Normalize the $q^d-1$ graph maps by common right composition with the inverse of one of them, so the set $\mathcal T$ contains $I$. Adjoin $0$ as the map for the horizontal component. Fix a nonzero vector $e$ to serve as $1$. Because differences are invertible, the values $eT$ for $T\in\mathcal T\cup\{0\}$ are distinct and exhaust $W$. Denote by $T_m$ the unique map with $eT_m=m$. Define

```math
m\cdot x=xT_m.
```

Then $e\cdot x=x$ and $m\cdot e=m$. Each nonzero left multiplication is invertible, and for fixed nonzero $x$ the values $xT_m$ also exhaust $W$. The product is left distributive by linearity, with the zero laws, and $m\cdot x-n\cdot x=c$ has a unique solution for $m\ne n$ by invertibility of $T_m-T_n$. This is the induced quasifield. Its graph lines have equation $y=m\cdot x+b$, equivalently the book's intercept convention after negating the second coordinate.

For an explicit family identify $W$ with $GF(q^d)$ over $GF(q)$ and take ordinary multiplication maps $T_m:x\mapsto mx$, with $e=1$. Their differences are multiplication by $m-n$, so they give the usual desarguesian plane. For $q=2,d=2$ one may use $I,M,M^2$ with $M=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$, since $M^2+M+I=0$.

(a) In normalized coordinates a necessary and sufficient condition for a desarguesian plane is that $\mathcal T\cup\{0\}$ be closed under addition and composition. Indeed addition closure gives $T_{m+n}=T_m+T_n$ by evaluation at $e$, hence right distributivity. Composition closure gives $T_mT_n=T_{n\cdot m}$ in row notation, hence associativity. The quasifield becomes a skewfield. Conversely a desarguesian plane is transitive for all centre-axis pairs, so [Exercise 6.4](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch06-s07-suppose-r-has-lip.tex#L15) makes its coordinatizing ring a skewfield, yielding both closures.

(b) The kernel consists of those $k$ for which $R_k:x\mapsto x\cdot k$ is additive and commutes with all $T_m$. This interprets the undefined $\nu$ in the printed kernel identity as $y$, the associativity condition $(xy)k=x(yk)$. Conversely any additive map $D$ commuting with all $T_m$ satisfies $D(m)=D(eT_m)=D(e)T_m=m\cdot D(e)$, so these maps are exactly the right multiplications by kernel elements. Each scalar map $x\mapsto cx$ for $c\in GF(q)$ commutes with all the $GF(q)$-linear $T_m$. Its value at $e$ is $ce$, giving a copy of $GF(q)$ inside the kernel. Therefore the kernel cannot be smaller than the ground field. In the ordinary field example it is the entire extension field.
