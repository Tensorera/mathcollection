# §7.2 — Counting orbit segments up to observational error

**Label:** §7.2 — Counting orbit segments up to observational error

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L165-L171)

Map $x$ to the ordered orbit segment $P_n(x)=(x,Tx,\ldots,T^{n-1}x)$ in $X^n$ with the maximum product metric. The distance between $P_n(x)$ and $P_n(y)$ is exactly $d_n(x,y)$. Thus $r_n(\varepsilon,X)$ is the smallest number of representative orbit segments needed to approximate every segment within error $\varepsilon$ at each matching time. The number $s_n(\varepsilon,X)$ is the largest number of segments that can be distinguished pairwise by more than $\varepsilon$ at some matching time.

The order and repetitions of observations matter, so the set notation for an orbit segment in line 171 is interpreted as an ordered list. Remark (5) compares these counts after at most a factor two change in resolution. Consequently Corollary 7.5.2 and Remark (9) give $h(T)=\lim_{\varepsilon\downarrow0}\limsup_{n\to\infty}n^{-1}\log r_n(\varepsilon,X)=\lim_{\varepsilon\downarrow0}\limsup_{n\to\infty}n^{-1}\log s_n(\varepsilon,X)$. These are exponential growth rates at successively finer resolutions.
