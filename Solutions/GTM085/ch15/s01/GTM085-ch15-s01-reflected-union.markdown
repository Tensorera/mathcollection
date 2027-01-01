# 15.1.4, Remark (10)

**Label:** 15.1.4, Remark (10)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L255-L262)

**Source defect.** Although $\widehat{\overline\mu}(n)=\overline{\widehat\mu(-n)}$, the proposed averaging need not preserve data on $E$. Take $E=\{1\}$, prescribe $\psi(1)=\psi(-1)=1$, and let $\mu$ have density $e^{ix}$ against normalized Haar measure. Then $\widehat\mu(1)=1$ but $\widehat\mu(-1)=0$, so the proposed average has coefficient $1/2$ at both indices.

Here is a proof of the actual union assertion using the precision interpolation result in Remark (4). Reflection preserves the Sidon inequality by replacing $x$ with $-x$, so $-E$ is Sidon. Put $A=E$ and $D=(-E)\setminus E$, a Sidon subset of $-E$. The two sets are disjoint. For bounded data $h$ on their union, apply Drury interpolation on each piece with accuracy $1/4$, after normalizing by $\|h\|_\infty$. The sum of the two measures has norm at most $C\|h\|_\infty$ and agrees with $h$ to error at most $\|h\|_\infty/4$ throughout the union, since only the other piece contributes error. Empty pieces may be omitted.

Repeat with the residual data. The norms are bounded by $C4^{-j}\|h\|_\infty$ at stage $j$, so the measures sum in total variation. Their transforms converge uniformly and the residual tends to zero. This gives exact interpolation and proves the result by 15.1.4(d).
