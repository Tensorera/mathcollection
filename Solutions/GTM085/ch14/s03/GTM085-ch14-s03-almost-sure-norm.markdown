# 14.3.6 (finiteness and completeness of the almost sure norm)

**Label:** 14.3.6 (finiteness and completeness of the almost sure norm)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch14-s03-applications-to-fourier-series.tex#L166-L171)

For $f\in C_{\mathrm{a.s.}}$ let $X_N$ be the Fejér polynomial of the signed coefficients $\rho_n\widehat f(n)$ and put $Z_N=\|X_N\|_\infty$. Almost surely these polynomials converge uniformly to the continuous representative $X$ of the randomized Fourier series. Thus $X$ is measurable as a $C(T)$-valued limit, and $\sup_NZ_N<\infty$ almost surely. Choose $M$ with $\Pr(\sup_NZ_N\leq M)>1/2$.

Changing a single sign at coordinate $n$ changes $Z_N$ by at most $2|\widehat f(n)|$. The bounded-differences inequality for independent signs therefore gives $\Pr(Z_N\leq\mathbb EZ_N-u)\leq\exp(-u^2/(2\|f\|_2^2))$ for $u>0$ when $f\ne0$. This inequality follows by exposing the signs successively, applying Hoeffding's lemma to the conditional expectation increments of ranges at most $2|\widehat f(n)|$, and optimizing the exponential Markov bound. Taking $u=\mathbb EZ_N-M$ when positive gives $\mathbb EZ_N\leq M+\sqrt{2\log2}\|f\|_2$. Fatou proves $\mathbb E\|X\|_\infty<\infty$. Zero input is immediate.

The map $f\mapsto X$ is linear by uniqueness of Fourier coefficients, and $\|X(\omega)\|_\infty\geq\|X(\omega)\|_2=\|f\|_2$ almost surely. Thus its $L^1(\mathcal C,C(T))$ norm is indeed a norm on the given space. If $f_j$ is Cauchy in this norm, it converges in $L^2(T)$ to some $f$, and the associated $X_j$ converge in $L^1(\mathcal C,C(T))$ to some $X$. A subsequence converges uniformly in $x$ for almost every $\omega$. Passing to each Fourier coefficient gives $\widehat{X(\omega)}(n)=\rho_n(\omega)\widehat f(n)$ simultaneously for all $n$. Hence $f\in C_{\mathrm{a.s.}}$ and the original sequence converges in the asserted norm.
