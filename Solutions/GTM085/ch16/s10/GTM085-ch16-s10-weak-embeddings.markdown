# 16.10.1 (embeddings of weak Lᵖ)

**Label:** 16.10.1 (embeddings of weak Lᵖ)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s10-multipliers-of-weak-type-p-p.tex#L21)

Use normalized Haar measure and put $B=W_p(f)$. Then $D_f(t)\leq\min(1,B^pt^{-p})$. For $0<q<p$, integration of the distribution function gives

$$\|f\|_q^q\leq q\int_0^B t^{q-1}\,dt+qB^p\int_B^\infty t^{q-p-1}\,dt=\frac{p}{p-q}B^q.$$

This proves $L^{p,\infty}\subset L^q$. Chebyshev gives $W_p(f)\leq\|f\|_p$, proving the other inclusion. It is strict. In the coordinate $u=x/(2\pi)\in(0,1)$ let $f(u)=u^{-1/p}$. Then $D_f(t)=\min(1,t^{-p})$, so $W_p(f)=1$, whereas $\int_0^1|f(u)|^p\,du=\int_0^1du/u=\infty$.
