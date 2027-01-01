# II. The method of indicators. 2.

**Label:** II. The method of indicators. 2.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L24)

**Status:** Solved

On an outcome with $R=t$, exactly $\binom ts$ terms in $J_s$ are one. Thus $J_s=\binom Rs$ and $k!J_k=R(R-1)\cdots(R-k+1)$, proving (d). The binomial theorem gives $\sum_s(u-1)^sJ_s=u^R=\sum_r u^rI_{[r]}$, proving (a) as a polynomial identity.

Taking expectations and comparing coefficients of $u^r$ gives (b), $P_{[r]}=\sum_{k=r}^m(-1)^{k-r}\binom kr S_k$. Conditioning on $R$ gives $S_k=\sum_{t=k}^m\binom tkP_{[t]}$. For $k\ge1$, use $\binom Rk=\sum_{t=k}^R\binom{t-1}{k-1}$ by counting subsets according to their largest element. Expectation gives the tail sum in (c). At $k=0$ the last expression requires a separate convention, and directly $S_0=1$.
