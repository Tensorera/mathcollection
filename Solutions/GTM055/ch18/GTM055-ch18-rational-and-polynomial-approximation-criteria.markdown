# Chapter 18 · Rational and polynomial approximation criteria

**Label:** Precise (but quite complicated) necessary and sufficient conditions on the compact set $K$ in order that $\mathcal{R}(K)$ coincide with $\mathcal{A}(K)$ are known.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L847)

**Status:** Solved

For the sample rational-approximation assertion, a finite subcover of the indicated neighborhoods of $K$ meets only finitely many components of $\mathbb C\setminus K$. Every bounded complementary component has a nonempty boundary contained in $K$, so it meets one of those neighborhoods. There is only one unbounded component. Hence the complement has finitely many components. The finite-connectivity form of the rational approximation theorem, a special case of the approximation result attributed to Vituškin in this paragraph, gives uniform rational approximation with poles off $K$ for every continuous function analytic in $K^\circ$. Therefore $R(K)=A(K)$.

For the polynomial criterion, if the complement is connected, Mergelyan's theorem as cited in the source gives uniform polynomial approximation for every member of $A(K)$, and Proposition 18.11 gives equality. Conversely, if $G$ is a hole and $a\in G$, the function $1/(z-a)$ is analytic on a neighborhood of $K$ and belongs to $A(K)$. Polynomial approximation would make $(z-a)p_n(z)-1$ uniformly small on $\partial G$, hence at $a$ by the maximum modulus principle, although its value there is $-1$. Thus $P(K)\ne A(K)$. This establishes the converse and explains the role of the cited approximation theorems in the sufficiency assertions.
