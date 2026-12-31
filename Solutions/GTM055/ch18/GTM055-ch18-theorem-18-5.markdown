# Chapter 18 · Theorem 18.5 (Stone–Weierstrass Theorem).

**Label:** Theorem 18.5 (Stone–Weierstrass Theorem).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L541-L544) · [Proof continuation](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L628-L644)

**Status:** Solved

First let $A$ be a closed strongly separating real subalgebra. Proposition 18.8 makes it a lattice, and Lemma 18.9 permits interpolation of any two prescribed real values at distinct points. At a single point $x$ any value can be prescribed by scaling a member nonzero at $x$.

Fix $g\in C_{\mathbb R}(X)$ and $\varepsilon>0$. For a fixed $y$ and every $x$, choose $f_x\in A$ with $f_x(x)=g(x)$ and $f_x(y)=g(y)$. The open sets $\{t:f_x(t)>g(t)-\varepsilon\}$ cover $X$. Choose a finite subcover and take the pointwise maximum $F_y$ of the corresponding functions. Then $F_y\in A$, $F_y(y)=g(y)$ and $F_y>g-\varepsilon$ everywhere. As $y$ varies, the open sets $\{t:F_y(t)<g(t)+\varepsilon\}$ cover $X$. Choose a finite subcover and take the pointwise minimum $G$ of those $F_y$. It belongs to $A$ and satisfies $g-\varepsilon<G<g+\varepsilon$ everywhere. Compactness gives $\|G-g\|_\infty<\varepsilon$. Closedness now implies $g\in A$. The empty space is immediate.

For a closed self-conjugate complex algebra, its real-valued part is a closed strongly separating real algebra by Lemma 18.6. The first part gives all real continuous functions. Combining real and imaginary parts gives every complex continuous function. This proves both assertions without requiring the algebra to contain constants initially.
