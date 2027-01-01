# Appendix 3, Lemma 1

[Source](../../../../ConvertedLatex%28EN%29/GTM029/chapters/back03-s03-valuation-ideals.tex#L40) · [Criterion (b)](../../../../ConvertedLatex%28EN%29/GTM029/chapters/back03-s03-valuation-ideals.tex#L14)

**Status:** Solved

Use $v(0)=+\infty$. By criterion (b), membership in a $v$-ideal is preserved when an element of $R$ is replaced by one of greater or equal value. Fix $x,y\in R$ with $v(y)\ge v(x)$.

**Radical.** If $x\in\sqrt{\mathfrak A}$, choose $n\ge1$ with $x^n\in\mathfrak A$. Then $v(y^n)\ge v(x^n)$, so $y^n\in\mathfrak A$ and $y\in\sqrt{\mathfrak A}$.

**Intersection.** If $x\in\mathfrak A\cap\mathfrak B$, apply the criterion separately to the two ideals. Both contain $y$.

**Ideal quotient.** If $x\in\mathfrak A:\mathfrak C$, for each nonzero $c\in\mathfrak C$ we have $xc\in\mathfrak A$ and $v(yc)\ge v(xc)$. Thus $yc\in\mathfrak A$, which holds for $c=0$ as well. Consequently $y\mathfrak C\subseteq\mathfrak A$, proving $y\in\mathfrak A:\mathfrak C$. This includes $\mathfrak C=0$, when the quotient is $R$.
