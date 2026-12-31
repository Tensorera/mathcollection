# Chapter 17 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L105-L131)

**Status:** Solved

The displayed power formula requires $1\le p<\infty$ for the intended Minkowski inequality. Put $C=\int_Y\|f(\cdot,y)\|_p\,d\nu(y)$ and $H(x)=\int_Y|f(x,y)|\,d\nu(y)$, a measurable extended function by Tonelli. For $p=1$, Tonelli gives $\|H\|_1=C$. For $p>1$, take $q=p/(p-1)$ and any nonnegative $u\in L_q(X)$. Tonelli and Hölder yield

$$\int_XHu\,d\mu=\int_Y\int_X|f(x,y)|u(x)\,d\mu(x)\,d\nu(y)\le C\|u\|_q.$$

Choose finite-measure $X_n\uparrow X$ and put $H_n=\chi_{X_n}\min(H,n)$. Taking $u=H_n^{p-1}$ gives $\|H_n\|_p^p\le C\|H_n\|_p^{p-1}$, so $\|H_n\|_p\le C$. Monotone convergence gives $\|H\|_p\le C$. Thus $H$ is finite almost everywhere, the inner complex integral exists almost everywhere and is measurable by applying Tonelli to its positive and negative real and imaginary parts on the finite-section set. Its modulus is bounded by $H$, proving the desired inequality.

For Lemma 17.3 with finite $p$, take counting measure on $Y=\mathbb N$ and $f(x,n)=|g_n(x)|$. If $X$ is arbitrary, restrict to the union of the supports of the $g_n$, a sigma-finite set because their positive level sets have finite measure. The inequality gives $\|\sum_n|g_n|\|_p\le\sum_n\|g_n\|_p$, so the series converges absolutely almost everywhere and its sum has the claimed bound. At infinity remove the countable union of exceptional sets where $|g_n|>\|g_n\|_\infty$ and apply the numerical majorant.

The source does not explicitly specify the exponent range. For $0<p<1$ the assertion fails on two-point counting spaces with $f(i,j)=\chi_{\{i=j\}}$, since the proposed inequality becomes $2^{1/p}\le2$. The infinity endpoint has a separate essential-supremum formulation, obtained from $|f(x,y)|\le\|f(\cdot,y)\|_\infty$ for product-almost every pair by Tonelli, followed by integration in $y$.
