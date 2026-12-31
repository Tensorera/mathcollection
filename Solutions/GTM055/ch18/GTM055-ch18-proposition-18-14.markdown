# Chapter 18 · Proposition 18.14.

**Label:** Proposition 18.14.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L765-L807)

**Status:** Solved

Discard points of $P$ in $K$, which are unnecessary for the component condition. Let $L$ be the span of rational functions with poles in the remaining set, restricted to $K$. By Hahn–Banach it suffices to prove that every continuous functional annihilating $L$ also annihilates $f|_K$. Represent such a functional by a regular measure $\xi$ using Theorem 18.3 and put

$$h(w)=\int_K\frac{d\xi(z)}{z-w},\qquad w\notin K.$$

For any $a\notin K$ and $|w-a|<d(a,K)$, the series $\sum_{n\ge0}(w-a)^n/(z-a)^{n+1}$ converges uniformly in $z\in K$ to $(z-w)^{-1}$. Integrating term by term proves analyticity of $h$. If $a\in P\setminus K$, each coefficient integral vanishes by annihilation of the rational functions $(z-a)^{-n-1}$. Hence $h$ is zero on a disk about $a$, and the identity theorem gives zero throughout its complementary component.

If infinity is the available point in the unbounded component, the polynomials are admissible. For $|w|>\max_K|z|$, expand $(z-w)^{-1}=-\sum_{n\ge0}z^n/w^{n+1}$ uniformly on $K$. Every coefficient integral vanishes. The identity theorem again gives zero on the component. The hypothesis on $P$ now gives $h=0$ everywhere off $K$.

Choose an oriented envelope $\gamma$ of $K$ in the domain of $f$. Cauchy's formula gives $f(z)=(2\pi i)^{-1}\int_\gamma f(w)/(w-z)\,dw$ on $K$. The trace and $K$ are disjoint compact sets, so this kernel is bounded and continuous on their product. Finite variation and finite length justify interchange of integration. We obtain

$$\int_Kf\,d\xi=-\frac1{2\pi i}\int_\gamma f(w)h(w)\,dw=0.$$

Thus $f|_K\in\overline L$. Finite sums of admissible rational functions remain admissible, so choosing approximation errors $1/n$ gives the required sequence. The measure differential in the converted display at line 804 is read as $d\xi$, distinct from the contour variable.
