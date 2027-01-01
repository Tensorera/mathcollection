# Chapter 18 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L43)

**Status:** Solved

Continuity of $F$ gives $f\circ F\in C(X)$ for every $f\in C(Y)$. Composition preserves linear combinations, products and the constant one. Moreover $\|\Phi_F(f)\|_X=\sup_{y\in F(X)}|f(y)|\le\|f\|_Y$, with equality if $F$ is onto. Thus the pullback is a contraction and is an isometry for surjective $F$.

The injectivity hypothesis printed as “if $f$ is one-to-one” must refer to $F$. If $F$ is injective, compactness of $X$ and the Hausdorff property of $Y$ make $F$ a homeomorphism onto the closed set $F(X)$. Given $g\in C(X)$, define $h=g\circ F^{-1}$ on $F(X)$. The compact Hausdorff space $Y$ is normal, so Tietze extension applied to the real and imaginary parts gives $f\in C(Y)$ extending $h$. Then $f\circ F=g$, proving surjectivity of $\Phi_F$. For a homeomorphism its inverse is $\Phi_{F^{-1}}$. The two maps are isometries and preserve multiplication and the unit, giving the unital Banach algebra isomorphism.
