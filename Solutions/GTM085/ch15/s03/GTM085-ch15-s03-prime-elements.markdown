# 15.3.4 (factorization obstructions)

**Label:** 15.3.4 (factorization obstructions)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L171-L185)

If $f=g*h$ with $g,h\in L^p$ and $1<p\leq2$, Hausdorff–Young and Cauchy–Schwarz give $\sum|\widehat f|^{p'/2}\leq(\sum|\widehat g|^{p'})^{1/2}(\sum|\widehat h|^{p'})^{1/2}<\infty$. Thus divergence obstructs factorization in this range.

**Source defect.** The first test as stated for every $p>1$ fails when $p>2$. For finite $p>2$ put $r=p'/2<1$ and choose $1/2<a\leq1/p'$. On an infinite Sidon set $E=\{n_j\}$ prescribe $\widehat g(n_j)=j^{-a}$ and zero elsewhere. This belongs to $\ell^2$, so 15.3.1 gives $g\in L^p$. Then $f=g*g$ is a factorization but $\sum|\widehat f|^r=\sum j^{-ap'}=\infty$. At $p=\infty$ take $g$ to be the indicator of a semicircle. Its nonzero odd Fourier coefficients have magnitude $1/(\pi|n|)$, so $f=g*g$ gives $\sum|\widehat f|^{1/2}=\sum|\widehat g|=\infty$.

The Sidon-set obstruction is valid throughout $1<p\leq\infty$. By 15.3.3 and its first remark, $\widehat g|E$ and $\widehat h|E$ are square summable. Hence $\sum_{n\in E}|\widehat f(n)|\leq\|\widehat g|E\|_2\|\widehat h|E\|_2<\infty$. Divergence on any Sidon set therefore proves primeness.
