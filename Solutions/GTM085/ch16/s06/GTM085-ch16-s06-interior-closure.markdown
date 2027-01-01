# 16.6.2

**Label:** 16.6.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s06-banach-algebras-applied-to-multipliers.tex#L36)

Suppose $\phi\in(p,p)\cap c_0$ and $|1/q-1/2|<|1/p-1/2|$. By duality replace $p$ by $p'$ if needed so that $1/q$ lies between $1/p$ and $1/2$. Then $1/q=t/p+(1-t)/2$ for $0\leq t<1$.

Set $\phi_N=\phi\widehat F_N$, using the Fejér kernel. Each $\phi_N$ is finitely supported and hence lies in $\mathcal FL^1$. Since $\|F_N\|_1=1$, composition gives $\|\phi-\phi_N\|_{p,p}\leq2\|\phi\|_{p,p}$. Since $\phi\in c_0$ and $\widehat F_N(n)\to1$ pointwise with values in $[0,1]$, $\|\phi-\phi_N\|_{2,2}=\|\phi-\phi_N\|_\infty\to0$.

Interpolation now gives $\|\phi-\phi_N\|_{q,q}\leq(2\|\phi\|_{p,p})^t\|\phi-\phi_N\|_\infty^{1-t}\to0$, with the case $t=0$ immediate. Thus $\phi$ belongs to the stipulated closure $\mathfrak m_q$.
