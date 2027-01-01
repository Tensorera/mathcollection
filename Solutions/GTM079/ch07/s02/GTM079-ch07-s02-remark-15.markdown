# §7.2 Remarks (15)

**Label:** §7.2 Remarks (15)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L127)

For $T(x)=2x$ on $(0,\infty)$ with Euclidean metric $d$, $d_n(x,y)=2^{n-1}|x-y|$. A radius-$\varepsilon$ orbit ball covers an interval of length at most $2\varepsilon/2^{n-1}$. Hence $r_n(\varepsilon,[1,2])\ge2^{n-1}/(2\varepsilon)$, giving $h_d(T)\ge\log2$. Conversely every compact set is contained in a bounded positive interval, which can be covered by at most $1+C2^{n-1}/\varepsilon$ such balls with $C$ independent of $n$. Thus $h_d(T)=\log2$.

Define a strictly increasing map $L:(0,\infty)\to\mathbb R$ on $2^j\le x\le2^{j+1}$ by $L(x)=j+2^{-j}x-1$. The adjacent formulas agree at their common endpoint. Its image on that interval is $[j,j+1]$, so $L$ is a homeomorphism onto the real line. Set $d'(x,y)=|L(x)-L(y)|$. This gives the original topology, and on $[1,2]$ it coincides with $d$. Since $L(2x)=L(x)+1$, doubling is an isometry for $d'$, giving $h_{d'}(T)=0$ by Remark (11). It is uniformly continuous in both metrics.

The metrics are not uniformly equivalent. The Euclidean distance between $2^{-j}$ and $2^{1-j}$ tends to zero while their $d'$-distance is one. In the other direction the points $2^j$ and $2^j+1$ have $d'$-distance $2^{-j}$ and Euclidean distance one. Thus neither identity map is uniformly continuous.
