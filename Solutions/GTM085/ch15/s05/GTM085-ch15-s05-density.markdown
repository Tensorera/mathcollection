# 15.5.1 (density and extension of the inequality)

**Label:** 15.5.1 (density and extension of the inequality)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L12-L18)

For $1\leq p<\infty$ and $f\in L_E^p$, let $P_N=F_N*f$. Its coefficients are $(1-|n|/(N+1))_+\widehat f(n)$, hence $P_N\in\mathbf T_E$. Translation continuity in $L^p$ and the approximate identity property give $P_N\to f$ in $L^p$. Explicitly $\|P_N-f\|_p\leq\int F_N(y)\|f(\cdot-y)-f\|_p\,dm(y)$. The integral over a small neighborhood is uniformly small by translation continuity, and on its complement it tends to zero because the Fejér mass there tends to zero. This proves the requested density.

If $1\leq p<q<\infty$ and (15.5.1) holds on polynomials, apply it to $P_N-P_M$. These differences tend to zero in $L^p$, hence also in $L^q$. Completeness gives a limit $g\in L^q$. Since $\|u\|_p\leq\|u\|_q$ on normalized measure, both limits coincide in $L^p$, so $f=g$ almost everywhere. Passing to the limit gives $\|f\|_q\leq B\|f\|_p$.
