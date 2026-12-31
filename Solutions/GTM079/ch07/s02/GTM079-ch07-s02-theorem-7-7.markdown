# Theorem 7.7

**Label:** Theorem 7.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L187-L217)

(i) Let $F$ be a minimum $(n,\delta/2)$-spanning set for $X$. For every $y\in F$ and $0\le i<n$, the closed ball $\overline B(T^iy;\delta/2)$ has diameter at most $\delta$. By the Lebesgue number convention of Theorem 0.20 it lies in some $A_{i,y}\in\alpha$. The closed orbit ball about $y$ of radius $\delta/2$ is thus contained in $\bigcap_{i=0}^{n-1}T^{-i}A_{i,y}$. These intersections for $y\in F$ cover $X$. Hence

$N(\bigvee_{i=0}^{n-1}T^{-i}\alpha)\le r_n(\delta/2,X)\le s_n(\delta/2,X)$,

where the second inequality is Remark (5). The dotted $\delta$ in line 196 denotes the same Lebesgue number.

(ii) Suppose $\operatorname{diam}\gamma\le\varepsilon$. Two points lying in one member of $\bigvee_{i=0}^{n-1}T^{-i}\gamma$ have images at distance at most $\varepsilon$ at every observation time. Their $d_n$-distance is therefore at most $\varepsilon$. A separated set with strict threshold $\varepsilon$ meets each join member at most once. Every subcover of the join must have at least as many members as a maximum separated set. Combining with Remark (5) yields $r_n(\varepsilon,X)\le s_n(\varepsilon,X)\le N(\bigvee_{i=0}^{n-1}T^{-i}\gamma)$.
