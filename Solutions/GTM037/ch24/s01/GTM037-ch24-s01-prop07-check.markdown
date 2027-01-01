# Proposition 24.7. — Congruences, kernels and quotient algebras

**Label:** Proposition 24.7.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch24-equational-logic.tex#L90)

**Status:** Solved

For (i), let $R$ be a congruence. If $a_jRb_j$ for every argument, congruence compatibility gives $O^{\mathfrak A}(\vec a)R O^{\mathfrak A}(\vec b)$. Thus the quotient operation defined by $O^{\mathfrak A/R}([\vec a])=[O^{\mathfrak A}(\vec a)]$ is independent of representatives. This equation says exactly that the class map is a homomorphism, and every class has a representative, proving surjectivity.

For (ii), equality of images under $f$ is an equivalence relation. If $f(a_j)=f(b_j)$ for every argument, then $f(O^{\mathfrak A}(\vec a))=O^{\mathfrak B}(f\vec a)=O^{\mathfrak B}(f\vec b)=f(O^{\mathfrak A}(\vec b))$. Hence $\ker f$ is a congruence.

For (iii), read $R=\ker f$ in the printed quotient. Define $g(f(a))=[a]_R$. Surjectivity of $f$ makes this a map on all of $B$, and $f(a)=f(b)$ iff $[a]_R=[b]_R$ proves both well-definedness and injectivity. Every class occurs, so $g$ is bijective. For any tuple of preimages, $g(O^{\mathfrak B}(f\vec a))=g(f(O^{\mathfrak A}(\vec a)))=[O^{\mathfrak A}(\vec a)]_R=O^{\mathfrak A/R}(g(f\vec a))$. Thus $g$ is an isomorphism in the algebraic language and $g\circ f=[\,]_R$.
