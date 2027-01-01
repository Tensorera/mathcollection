# §7.2 Remarks (4)

**Label:** §7.2 Remarks (4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s02-bowen-s-definition.tex#L36)

Here is an example satisfying the section's uniform continuity hypothesis. Let $X=\mathbb N_0\times[0,1]$. Give distinct levels distance $2$, and on level $j$ put $d((j,x),(j,y))=|x-y|^{2^{-j}}$. The powers between zero and one give metrics by subadditivity of $t^a$ for $0<a\le1$. Each level has diameter at most one, so the cross-level distances satisfy the triangle inequality as well.

Define $T(j,x)=(j+1,x)$. Within any level the new distance is the square root of the old distance. Thus $d(u,v)<\min(1,\epsilon^2)$ implies $d(Tu,Tv)<\epsilon$, proving uniform continuity. Take the compact set $K=\{0\}\times[0,1]$ and $0<\varepsilon<1$. A spanning center that covers a point of $K$ must be on level zero. The orbit metric on $K$ is $|x-y|^{2^{-(n-1)}}$. Each orbit ball therefore covers an interval of ordinary length at most $2\varepsilon^{2^{n-1}}$. Covering the unit interval requires $r_n(\varepsilon,K)\ge(2\varepsilon^{2^{n-1}})^{-1}$. Its normalized logarithm tends to infinity. Thus $r(\varepsilon,K,T)=\infty$, as asserted.
