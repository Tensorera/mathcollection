# 15.3.3, Remark (2)

**Label:** 15.3.3, Remark (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L155-L169)

**Source defect.** The input at line 155 should be $f\in L^1(T)$, consistent with (15.3.13). The Fourier transform of a sequence in $\ell^1(\mathbb Z)$ would instead be a continuous function on the circle.

For integers $k,m\geq1$ put $A_{k,m}=\{f\in L^1:\sum_{n\in E}|\widehat f(n)|^k\leq m^k\}$. These sets are closed because the inequality is equivalent to all finite subsum inequalities and coefficients are continuous. The hypothesis makes their union all of $L^1$, since $\ell^q\subset\ell^k$ whenever $k\geq q$. Baire gives an $A_{k,m}$ containing a ball of radius $r>0$ about some $f_0$. For $\|h\|_1<r$, subtract the restrictions for $f_0+h$ and $f_0$ and use the $\ell^k$ triangle inequality. This gives $\|\widehat h|E\|_k\leq2m$. Scaling proves (15.3.13) for this finite $k$.

Apply the estimate to $F_N$. Its normalized $L^1$ norm is one, and $\widehat F_N(n)\to1$ for every fixed integer. Fatou gives $\#E\leq C^k$, proving finiteness directly. For the dual step in the text, a sequence $\psi\in\ell^{k'}$ supported on $E$ defines the bounded functional $f\mapsto\sum\widehat f(n)\psi(n)$ by (15.3.13). $L^1$ duality and reflection give a bounded function with coefficients $\psi$. On an infinite Sidon subset this would imply $\ell^{k'}\subset\ell^1$ by 15.1.4(b), contradicted by the sequence $1/j$ for $1<k'\leq\infty$.
