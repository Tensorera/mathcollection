# §9.1 Remarks (14)

**Label:** §9.1 Remarks (14)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s01-topological-pressure.tex#L94)

The scale on the right must change. As written the assertion fails already for zero potential. Take the one-sided full shift on $\{0,1,2\}$ with metric $d(x,y)=\sup_{j\geq0}4^{-j}|x_j-y_j|/2$ and scale $\varepsilon=3/4$. This metric induces the compact product topology since agreement through coordinate $j$ bounds the distance by $4^{-j-1}$ and disagreement there costs at least $4^{-j}/2$. The shift is $4$-Lipschitz. The oscillation hypothesis holds for every $\delta>0$. The constant sequence of ones has $d_n$-distance at most $1/2$ from every point, so $Q_n=1$ for every $n$, giving $Q(T,0,\varepsilon)=0$. There are $2^n$ mutually separated sequences obtained by taking the first $n$ symbols in $\{0,2\}$ and fixing the rest. At a differing index $i<n$ the shifted points have distance one, so $P_n\ge 2^n$. Hence $P(T,0,\varepsilon)\geq\log2$, contradicting the claimed inequality for $0<\delta<\log2$.

Under the printed strict oscillation assumption, the injection of Remark (12) works with any $0<r<\varepsilon/2$. Taking $n^{-1}\log$ and then $\limsup$ in $P_n(T,f,\varepsilon)\le e^{n\delta}Q_n(T,f,r)$ yields $P(T,f,\varepsilon)\leq\delta+Q(T,f,r)$. Under the corresponding non-strict distance bound one may take $r=\varepsilon/2$. To deduce the scale limit under the original hypothesis, take $r=\varepsilon/3$. For each fixed $\delta>0$ uniform continuity supplies the hypothesis at all sufficiently small scales. Use $Q(T,f,\varepsilon)\le P(T,f,\varepsilon)$ and let $\varepsilon\downarrow0$, then $\delta\downarrow0$, to obtain Theorem 9.1.
