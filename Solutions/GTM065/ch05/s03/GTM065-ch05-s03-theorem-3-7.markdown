# Theorem 3.7 — canonical basis of an irreducible representation

**Label:** Theorem 3.7 — canonical basis of an irreducible representation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s03-representations-of-sl-2-c-on-hermitian-exterior-algebras.tex#L183)

Write $X,Y,H$ for their represented operators and $v_j=Y^jv_0/j!$, where $Hv_0=\lambda v_0$ and $Xv_0=0$. The source's $\rho(Y^j)$ means $\rho(Y)^j$. (a) The weight shift gives $Hv_j=(\lambda-2j)v_j$. (b) The factorials give $Yv_j=(j+1)v_{j+1}$. (c) Expanding $[X,Y^j]=\sum_{a=0}^{j-1}Y^aHY^{j-1-a}$ on $v_0$ gives $j(\lambda-j+1)Y^{j-1}v_0$. Dividing by $j!$ proves $Xv_j=(\lambda-j+1)v_{j-1}$ with $v_{-1}=0$.

Distinct weights force a last nonzero $v_m$. Applying (c) to $v_{m+1}=0$ gives $(\lambda-m)v_m=0$, hence $\lambda=m$. All higher powers vanish. The span of $v_0,\ldots,v_m$ is invariant under the three generators and nonzero, so irreducibility makes it all of $V$. Independence gives dimension $m+1$.
