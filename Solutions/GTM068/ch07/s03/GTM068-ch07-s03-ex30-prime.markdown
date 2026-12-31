# Exercise 7.30′

**Label:** 7.30′

**Status:** Solved

[Exercise](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s03-ex01-exercises.tex#L146) · [Relative bound definition](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch05-s01-closed-and-closable-operators-the-closed-graph-theorem.tex#L198)

Let $b$ be the relative bound. For every $d>b$ there is $a\ge0$ with $\|Af\|\le a\|f\|+d\|Tf\|$ on $D(T)$. The products below are bounded because each resolvent maps boundedly into the graph space and $A$ is bounded there.

**(a).** For real $t\ne0$ put $R_t=(itI-T)^{-1}$. Spectral calculus gives $\|R_t\|\le1/|t|$ and $\|TR_t\|\le1$. Hence $\|AR_t\|\le a/|t|+d$, so the upper limit as $t\to-\infty$ is at most $b$ after letting $d\downarrow b$. Conversely $Af=AR_t(itI-T)f$ for $f\in D(T)$, giving $\|Af\|\le\|AR_t\|(|t|\|f\|+\|Tf\|)$. Thus $b\le\|AR_t\|$ for each $t$, proving the limit.

**(b).** If $T\ge mI$, take $t>\max(0,-m)$ and put $Q_t=(tI+T)^{-1}$. Then $\|Q_t\|\le1/(t+m)$ and $\|TQ_t\|\le\max(1,|m|/(t+m))$ by bounding $|s|/(t+s)$ for $s\ge m$. Hence $\limsup_{t\to\infty}\|AQ_t\|\le d$ for every $d>b$. The factorization $Af=AQ_t(tI+T)f$ gives $b\le\|AQ_t\|$ as in (a). Combining the bounds proves the second limit.
