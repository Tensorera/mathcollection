# Chapter 19 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex09-problems.tex#L310-L316)

**Status:** Solved

The basis of $M_\delta$ meant in the source is the family $(x_\gamma)_{\gamma\in\Gamma_\delta}$, with $\Gamma_\delta$ its index set. By continuity and biorthogonality every coefficient outside that block vanishes on $M_\delta$. Conversely, if all outside coefficients vanish, the expansion of $x$ uses only the block, hence $x\in M_\delta$. This proves the displayed kernel identity and the existence of the restricted basis expansion. Extending competing coefficients by zero proves uniqueness.

Define $x_\delta=\sum_{\gamma\in\Gamma_\delta}\alpha_\gamma(x)x_\gamma$. Problem C gives these sums, their membership in $M_\delta$ and $\sum_\delta x_\delta=x$. For any other decomposition $x=\sum_\delta y_\delta$, applying $\alpha_\gamma$ for $\gamma\in\Gamma_\delta$ gives $\alpha_\gamma(x)=\alpha_\gamma(y_\delta)$ because all other blocks vanish under this functional. The restricted basis determines $y_\delta=x_\delta$.

For an ordinary Schauder basis, every subsequence in its inherited order is a basis of its closed span, with the same kernel description. Indeed, outside coefficients vanish there and deleting zeros from the ordinary expansion preserves convergence. Conversely the same argument places a vector with vanishing outside coefficients in the span. Any convergent block decomposition is again unique. Successive finite intervals in their original order always give a convergent decomposition by grouping consecutive terms, but arbitrary partitions need not give one.

For example in $c_0$ let $s_n=e_0+\cdots+e_n$. This is a Schauder basis with coefficients $a_n=x_n-x_{n+1}$, since the partial sum through $N$ equals $x_j-x_{N+1}$ at $j\le N$ and zero thereafter, and successive coordinate differences force uniqueness. For $x_n=(-1)^n/(n+1)$ the even coefficients $a_{2k}=1/(2k+1)+1/(2k+2)$ have divergent sum. The even subseries diverges at coordinate zero. A decomposition into even and odd closed spans would force the even component to have precisely this divergent basis expansion. Thus even a two-block partition can fail.
