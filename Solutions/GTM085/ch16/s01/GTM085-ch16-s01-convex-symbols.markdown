# 16.1.2(3)

**Label:** 16.1.2(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L36)

Put $d_j=a_j-a_{j+1}$. Convexity and monotonicity give $d_j\downarrow0$ and $\sum d_j=a_0$. In particular $jd_j\to0$, by comparison with twice the tail beginning at $\lfloor j/2\rfloor$. Let $F_j$ be the nonnegative Fejér kernel with coefficients $(1-|n|/(j+1))_+$. The series $K=\sum_{j\geq0}(j+1)(d_j-d_{j+1})F_j$ converges in $L^1$, since its nonnegative weights sum by telescoping to $a_0$. For $r=|n|$,

$$\widehat K(n)=\sum_{j\geq r}(j+1-r)(d_j-d_{j+1})=\sum_{j\geq r}d_j=a_r.$$

Consequently $U_\phi f=K*f$. Integration against total variation gives $\|K*\mu\|_1\leq\|K\|_1\|\mu\|_M$, and Young's inequality gives $\|K*f\|_p\leq\|K\|_1\|f\|_p$ for every $1\leq p\leq\infty$. For bounded $f$ the change under translation by $h$ is uniformly bounded by $\|T_hK-K\|_1\|f\|_\infty\to0$. Thus the output has a continuous representative.
