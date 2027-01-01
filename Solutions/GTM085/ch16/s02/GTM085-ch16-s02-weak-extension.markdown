# 16.2.5 (extension by weak convergence)

**Label:** 16.2.5 (extension by weak convergence)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s02-operators-commuting-with-translations-and-convolutions-m-operators.tex#L98)

The source's weak topologies here are $\sigma(L^\infty,L^1)$ and $\sigma(M,C)$, usually called weak-star topologies. Either commutation assumption gives $Ue_n=\phi(n)e_n$, by applying the frequency projection or by using translation eigenvectors. Thus the multiplier formula holds on polynomials.

For $f$ in either domain let $t_N=\sigma_Nf$. These polynomials converge weak-star to $f$, so the stated sequential continuity gives $Ut_N\to Uf$ in $G$. Testing at each frequency yields

$$\widehat{Uf}(n)=\lim_N\phi(n)\widehat t_N(n)=\phi(n)\widehat f(n).$$

The outputs already lie in $G$, proving $\phi\in(F,G)$ and $U=U_\phi$. In the convolution-commuting case the projection argument in fact works on the full domain without the extra assumption.
