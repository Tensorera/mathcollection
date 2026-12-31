# Theorem 27.18 — Verification of the four block maps

**Label:** Theorem 27.18. — Cases 1–4

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L393)

**Status:** Solved

In the displayed construction take zero as a permitted initial limit part and impose $f(0)=0$. There are $\mathfrak m$ successor indices free to choose, giving $2^{\mathfrak m}$ functions. In the segment beginning at zero or a limit $\beta$, write $b_j=2j+f(\beta+j)$ for $j<\omega$. Then $b_0=0$ and $d_j=b_{j+1}-b_j=2+f(\beta+j+1)-f(\beta+j)$ is respectively $2,3,1,2$ in Cases 1–4.

For $r\in\mathbb Q\cap[0,1)$ put $k=\lfloor d_jr\rfloor$. The four formulas are precisely $(\beta+j,r)\mapsto(\beta+b_j+k,d_jr-k)$. This maps the source block increasingly onto the consecutive target blocks with offsets $b_j,\ldots,b_{j+1}-1$. For a target offset $b_j+k$ and rational coordinate $s$, the inverse coordinate is $(k+s)/d_j$. Since the $b_j$ increase without bound, these half-open ranges partition the whole segment. Different limit segments are preserved in their original order. Thus the map is an increasing bijection. At coordinate zero its target offset is $2j+f(\beta+j)$, recovering the chosen bit and proving distinctness.
