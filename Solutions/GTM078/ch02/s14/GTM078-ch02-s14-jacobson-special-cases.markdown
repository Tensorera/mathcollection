# II§14 Example (2) after Theorem 14.19, cases n = 2, 3

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s14-equational-logic-and-fully-invariant-congruences.tex#L518-L522) · [Ring axioms](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s01-definition-and-examples-of-algebras.tex#L56-L66)

**Label:** II§14 Example (2) after Theorem 14.19, cases n = 2, 3

**Status:** Solved

For $n=2$, expanding $(x+x)^2=x+x$ gives $4x=2x$ and hence $2x=0$. Expanding $(x+y)^2=x+y$ gives $xy+yx=0$, whence $xy=-yx=yx$.

For $n=3$ assume $x^3=x$. A square-zero element $w$ is zero because $w=w^3=w^2w=0$. Every idempotent $e$ is central. In fact the elements $er-ere$ and $re-ere$ both have square zero by expansion and $e^2=e$. Thus $er=ere=re$ for every $r$. In applying this observation equationally below, $e$ is always a term whose idempotence has already been proved.

For any $x$, $x^4=x^2$, so $x^2$ is a central idempotent. The square of $x+x^2$ is central as well, and expansion gives $(x+x^2)^2=2x^2+2x$. Subtracting the central element $2x^2$ shows $2x$ is central. Now put $d=x^2-x$. Expansion gives $d^2=2d$, hence $d^3=4d$. Since $d^3=d$, we obtain $3d=0$. Thus $3x=3x^2$ is central. Subtraction gives $x=3x-2x$ central, so $xy=yx$.

Every use of centrality here abbreviates an identity commuting the indicated term with an arbitrary variable $r$. The calculations use substitution, distributive expansion, additive inverse laws and replacement of equal terms, and require no multiplicative identity.
