# Proposition 1.3 (Sobolev)

**Label:** Proposition 1.3 (Sobolev)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L103) · [Polar-coordinate check](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L126)

For $m=|\alpha|\le k$ the integral in the Schwarz estimate is $|S^{n-1}|\int_0^\infty r^{n-1+2m}(1+r^2)^{-s}dr$. Near zero the exponent $n-1+2m$ is greater than $-1$ for $n\ge1$. At infinity the integrand is comparable to $r^{n-1+2m-2s}$, which is integrable exactly when $s>m+n/2$. The source's hypothesis implies this for every $m\le k$.

Cauchy–Schwarz therefore gives $|\xi|^m\hat f\in L^1$ for all these $m$. In particular define $F(x)=\int e^{ix\cdot\xi}\hat f(\xi)d\xi$ using the source's inversion convention. Dominated convergence gives continuity, and differentiating under the integral through order $k$ is justified by the integrable majorants $|\xi|^m|\hat f|$. This gives continuous derivatives $\partial^\alpha F=\int e^{ix\cdot\xi}(i\xi)^\alpha\hat f(\xi)d\xi$. Fourier inversion in $L^2$ identifies $F$ with $f$ almost everywhere. Thus $F$ is the required representative. Dimension zero is immediate.
