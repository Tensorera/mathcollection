# Theorem 3.12 — Lefschetz decomposition of the Hermitian exterior algebra

**Label:** Theorem 3.12 — Lefschetz decomposition of the Hermitian exterior algebra

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s03-representations-of-sl-2-c-on-hermitian-exterior-algebras.tex#L406)

(a) Decompose into irreducible modules and take the weight $n-p$ part. Each contributing line is spanned by $L^ru$ for primitive $u$ of degree $p-2r$ and highest weight $d_r=n-p+2r$. The conditions $0\le r\le d_r$ and $p-2r\ge0$ give $\max(0,p-n)\le r\le\lfloor p/2\rfloor$. Grouping equal indices gives $\varphi=\sum_rL^r\varphi_r$. The reversed lower bound at line 436 is a sign error.

For a primitive coefficient, $\Lambda^rL^r\varphi_r=c_r\varphi_r$ where $c_r=r!d_r!/(d_r-r)!$, and any further contraction gives zero. Applying the highest power of $\Lambda$ to a relation and descending proves uniqueness. More explicitly, $\Lambda^r\varphi=c_r\varphi_r+\sum_{j>r}b_{rj}L^{j-r}\varphi_j$ with integer $b_{rj}$ obtained by multiplying the factors $a(d_j-a+1)$ for $a=j-r+1,\ldots,j$. Solving downwards shows $\varphi_r=\sum_{s\ge0}a_{r,s}L^s\Lambda^{r+s}\varphi$ with rational coefficients, as in (3.13) with $r$ fixed.

(b) On each contributing string, $L^{m+r}\varphi_r$ survives for nonzero $\varphi_r$ exactly when $m+r\le d_r$, equivalently $r\ge p-n+m$. The surviving terms are independent by the decomposition in degree $p+2m$, or directly by the irreducible direct sum. Thus $L^m\varphi=0$ forces all $\varphi_r$ with $r\ge\max(0,p-n+m)$ to vanish. The inclusive upper endpoint in the source's shortened sum contributes zero.

(c) For $p\le n$ put $m=n-p$. The threshold in (b) is zero, so every coefficient vanishes.
