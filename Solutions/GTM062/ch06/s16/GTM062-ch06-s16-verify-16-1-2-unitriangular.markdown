# 16.1.2. Example. Central series of the unitriangular group.

**Label:** 16.1.2. Example. Central series of the unitriangular group.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss01-definition.tex#L60)

**Status:** Solved

Let $J$ be the strictly upper triangular matrix algebra and $U_r=I+J^r$. The space $J^r$ consists of matrices supported in positions $j-i\ge r$, since a product of $r$ matrix units needs a chain of $r$ increasing steps and every such position is obtained by a suitable chain. Thus $U_r=\mathrm{UT}_n^r(K)$ and $U_n=1$.

For $g=I+A\in U_r$ and $h=I+B\in U_s$, the identity $[g,h]-I=g^{-1}h^{-1}(AB-BA)$ gives $[U_r,U_s]\le U_{r+s}$. Conversely, each transvection $I+aE_{ij}$ with $j-i\ge r+1$ is $[I+aE_{i,j-1},I+E_{j-1,j}]$. Such transvections generate $U_{r+1}$ by eliminating successive superdiagonals. Hence $[U_r,U_1]=U_{r+1}$ and $\gamma_rU_1=U_r$.

For the upper series we show that for $2\le r\le n$, the preimage of $Z(U_1/U_r)$ is $U_{r-1}$. One inclusion follows from the commutator bound. For the reverse, write $g=I+A$ outside $U_{r-1}$ and choose a nonzero entry $A_{ij}$ with $j-i<r-1$. If $j<n$, take $B=E_{j,j+1}$. Then $(AB-BA)_{i,j+1}=A_{ij}\ne0$. If $j=n$, necessarily $i>1$, and taking $B=E_{i-1,i}$ gives $(AB-BA)_{i-1,j}=-A_{ij}\ne0$. In either case the indicated entry lies on a superdiagonal of distance less than $r$. Thus $AB-BA\notin J^r$, so $g$ does not commute modulo $U_r$ with $I+B$.

It follows successively that $\zeta_kU_1=U_{n-k}$ for $0\le k\le n-1$. The nontriviality of $U_{n-1}$ gives class exactly $n-1$.
