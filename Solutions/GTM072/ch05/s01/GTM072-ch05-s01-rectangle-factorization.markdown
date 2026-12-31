# 5.1.4 Geometric Interpretation of Null-homologous Paths

**Label:** 5.1.4 — Factoring the deformation rectangle through a disc

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch05-s01-ss04-geometric-interpretation-of-null-homologous-paths.tex#L26-L28) · [Exercise 3.1.5.1](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch03-s01-ss05-homotopy.tex#L30)

Let $h:[0,1]^2\to C$ be a based contraction of $p$, with $h(s,0)=p(s)$ and the left, right and top sides all mapped to the basepoint. Their union $A$ is a closed boundary arc of the rectangle. Collapsing this arc gives a closed disc.

For an explicit justification, identify the rectangle with a round disc so that $A$ corresponds to a semicircle. Choose a continuous nondecreasing lift $u:\mathbb R\to\mathbb R$ of a degree-one circle map that is constant on this semicircle, strictly increasing on the complementary open semicircle, and satisfies $u(\theta+2\pi)=u(\theta)+2\pi$. Map polar coordinates to $r\exp(i((1-r)\theta+r u(\theta)))$. For $r<1$ the angular map is strictly increasing modulo $2\pi$ and is a homeomorphism of that circle. On the boundary its only nontrivial fibre is $A$. The map is continuous also at the origin, hence induces a homeomorphism of the compact quotient onto the disc.

Since $h$ is constant on $A$, it factors uniquely through this quotient by a continuous map $f:D^2\to C$. The remaining side supplies the boundary loop $p$ after its two endpoints coincide. This is the requested singular disc.
