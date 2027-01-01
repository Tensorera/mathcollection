# 16.3.5

**Label:** 16.3.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L131)

For $1\leq p<\infty$, the bounded functional $f\mapsto Uf(0)$ on $L^p$ has the form $\int h(-y)f(y)\,dm(y)$ for some $h\in L^{p'}$ by duality. Translation commutation gives $Uf(x)=U(T_{-x}f)(0)=(h*f)(x)$.

For $p=\infty$, put $h_j=UF_j$ for the Fejér kernels. For every bounded $f$, $(h_j*f)(0)=(F_j*Uf)(0)\to Uf(0)$ by continuity of $Uf$. Thus the functions $h_j$ are weakly Cauchy in $L^1$, since reflection ranges over every bounded test function. Weak sequential completeness of $L^1$ gives a weak limit $h\in L^1$. Hence $Uf(0)=(h*f)(0)$, and translating gives the formula everywhere.

Conversely, Hölder gives $\|h*f\|_\infty\leq\|h\|_{p'}\|f\|_p$. For finite $p$, translate $f$ in $L^p$ to obtain continuity of the convolution. For $p=\infty$, translate $h$ in $L^1$. Both commutation identities follow from convolution. The Fourier product formula now gives $(L^p,C)=\mathcal FL^{p'}$ for every indicated exponent.
