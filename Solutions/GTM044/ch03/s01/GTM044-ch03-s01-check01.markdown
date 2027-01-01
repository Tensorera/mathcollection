# Chapter III, §1 — Codimension of a hypersurface

**Label:** §1, codimension of a hypersurface

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch03-s01-introduction.tex#L14) · [Implicit mapping theorem](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch02-s03-implicit-mapping-theorems.tex#L66)

**Status:** Solved

Over $\mathbb C$, replace the nonconstant polynomial by the product of its distinct irreducible factors. Consider one such factor $q$. In characteristic zero some partial derivative $q_j$ is nonzero and has smaller degree. Since $q$ is prime, $q_j\notin(q)=I(V(q))$ by the Nullstellensatz. Thus there is a nonempty Zariski-open subset of $V(q)$ where $q_j\ne0$. It is dense because $V(q)$ is irreducible. There the implicit function theorem describes $V(q)$ as a graph over $n-1$ complex coordinates.

For an algebraic dimension check, choose a variable in which $q$ has positive degree. The other $n-1$ coordinate functions are algebraically independent modulo $(q)$, since no nonzero polynomial in those variables is divisible by $q$. The remaining coordinate is algebraic over their rational function field by the equation $q=0$. Thus the function field has transcendence degree $n-1$, which is the dimension of the irreducible affine variety. Every component therefore has codimension one, including when the union has singular points.

In projective space the defining equation is understood to be homogeneous of positive degree in $n+1$ coordinates. On an affine chart meeting a given component its dehomogenized equation defines a hypersurface, giving the same dimension $n-1$. In particular two isolated points in $\mathbb C^2$ cannot constitute a single polynomial hypersurface.
