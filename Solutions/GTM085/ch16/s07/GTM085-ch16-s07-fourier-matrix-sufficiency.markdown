# 16.7.6 (sufficiency of (16.7.4) and uniqueness)

**Label:** 16.7.6 (sufficiency of (16.7.4) and uniqueness)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L116)

Suppose $|\phi(n,m)|\leq C(1+|n|)^k(1+|m|)^k$, enlarging $k$ to a nonnegative integer if necessary. For smooth $f$, put $b_n=\sum_m\phi(n,m)\widehat f(m)$. Integration by parts gives $\sum_m(1+|m|)^k|\widehat f(m)|\leq C_kp_{k+2}(f)$, so the series is absolutely convergent and $|b_n|\leq C'(1+|n|)^kp_{k+2}(f)$. Thus $b$ is tempered and determines a unique distribution $Uf$.

Explicitly, $(Uf)(h)=\sum_{n,m}\phi(n,m)\widehat f(m)\widehat h(-n)$. Its absolute value is at most $C''p_{k+2}(f)p_{k+2}(h)$ by the preceding summability bound in both variables. This proves linearity and continuity, also for uniform convergence over bounded sets of tests. The coefficients recover the original matrix on the inputs $e_m$, giving the inverse correspondence.
