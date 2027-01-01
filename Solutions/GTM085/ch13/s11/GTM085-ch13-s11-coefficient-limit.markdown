# 13.11.1(2) (identification of the limiting coefficients)

**Label:** 13.11.1(2) (identification of the limiting coefficients)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-theorems-of-hardy-and-littlewood-marcinkiewicz-and-zygmund.tex#L8-L25) · [Limit step](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-theorems-of-hardy-and-littlewood-marcinkiewicz-and-zygmund.tex#L69-L85)

Put $P_N=\sum_{|k|\leq N}\phi(k)e_k$. Inequality (13.11.8) bounds $\|P_{N'}-P_N\|_q$ by $A_{q'}$ times the $q$th root of the weighted tail $\sum_{N<|k|\leq N'}(1+|k|)^{q-2}|\phi(k)|^q$. This tends to zero uniformly in $N'>N$, so completeness gives $P_N\to f$ in $L^q$.

On normalized Haar measure $|\widehat f(n)-\widehat P_N(n)|\leq\|f-P_N\|_1\leq\|f-P_N\|_q$. For fixed $n$, orthogonality gives $\widehat P_N(n)=\phi(n)$ once $N\geq|n|$. Thus $\widehat f(n)=\phi(n)$ for every $n$. Passing to the limit in (13.11.7), using continuity of the norm and monotone convergence of the partial weighted sums, gives exactly (13.11.4).
