# 16.4.6(3)

**Label:** 16.4.6(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L181)

Let $w_n=1+|n|$, $\alpha=1/p-1/2$ and $\gamma=1/q'-1/2=1/2-1/q$. Both are nonnegative and $\alpha+\gamma=1/s$. For $f\in L^p$ and $h\in L^{q'}$, the weighted Fourier estimate of Exercise 13.9(1) gives

$$\|w^{-\alpha}\widehat f\|_2\leq A_p\|f\|_p,\qquad \|w^{-\gamma}\widehat h\|_2\leq A_{q'}\|h\|_{q'}.$$

Since $|\phi(n)|\leq Mw_n^{-\alpha-\gamma}$, Cauchy–Schwarz gives

$$\left|\sum_n\phi(n)\widehat f(n)\overline{\widehat h(n)}\right|\leq MA_pA_{q'}\|f\|_p\|h\|_{q'}.$$

In particular this pairing defines a bounded conjugate-linear functional on $L^{q'}$. Since $1<q'<\infty$, duality gives $g\in L^q$ with $\|g\|_q\leq MA_pA_{q'}\|f\|_p$. Testing on $h=e_n$ gives $\widehat g(n)=\phi(n)\widehat f(n)$. Thus $\phi\in(p,q)$ with the required norm bound. For $p=q=2$ the weights equal one and the argument reduces to Plancherel.
