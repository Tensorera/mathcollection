# Theorem 31.9 — Reflection below the first uncountable strongly inaccessible cardinal

**Label:** Theorem 31.9

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L94)

**Status:** Solved

Suppose $m$ is the first uncountable regular strong limit and is weakly compact. Use a well-order with a last point and require every position $\alpha<m$ to exist by $\exists x\varphi_\alpha(x)$. Add a sentence saying that each point $x$ is zero, a successor, the position $\omega$, or has one of the following certificates.

* There is $d<x$ and a partial function from the predecessors of $d$ into the predecessors of $x$ with cofinal range there.
* There is $d<x$ and an injection of the predecessors of $x$ into the subsets of the predecessors of $d$.

These are first-order conditions on additional ternary predicates $F(x,u,v)$ and $G(x,u,v)$. Require functionality and boundedness for the first certificate, and bounded sections with distinct sections for distinct $u<x$ for the second. Apply these conditions only when their certificate is selected, using unary predicates to mark the choices.

Every fragment of size $<m$ is realized on $\beta+1$ for some $\beta<m$ above all requested positions, by regularity. Every nonzero limit ordinal $x\le\beta$ other than $\omega$ either has cofinality $<x$ or is an uncountable regular cardinal. In the first case choose a cofinal map from $\operatorname{cf}(x)$, and in the second choose $d<x$ with $2^{|d|}\ge x$ and an injection into $\mathcal P(d)$, using minimality of $m$. These choices define all the extra relations.

A full model would be an ordinal with last point containing the position $m$. At $m$ the first certificate contradicts regularity and the second contradicts the strong-limit property. The other alternatives also fail. This contradicts weak compactness. The source’s (4) needs a guard because zero has no smaller bound, (6) needs to be restricted to the second certificate, and (9) needs a zero case. Noncardinal limit ordinals must also receive certificates.
