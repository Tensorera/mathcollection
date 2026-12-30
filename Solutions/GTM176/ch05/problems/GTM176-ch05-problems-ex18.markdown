# GTM176 · Problem 5-18

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Fermi coordinates: $(x^1,\dots,x^p)$ are coordinates on an open set $W_0\subseteq P$, $(E_1,\dots,E_{n-p})$ is a local orthonormal frame for $NP$ over $W_0$, and the point with coordinates $(x,v)$ is $E\big(q,v^jE_j|_ q\big)=\exp_q(v^jE_j|_ q)$, where $q\in W_0$ has the coordinates $x$.

**(a)** The points of $P\cap U_0$ are the images of the zero section, i.e. $v=0$: $E$ is injective on the set considered and $E(q,0)=q$.

**(c)** For $v=v^jE_j|_ q$, $\gamma_v(t)=\exp_q(tv)=E(q,tv^jE_j|_ q)$ has the coordinates $(x(q),tv^1,\dots,tv^{n-p})$.

**(b)** At $q\in P\cap U_0$, by (c) $\partial/\partial v^j|_ q=E_j|_ q$ and $\partial/\partial x^i|_ q$, $i\le p$, is tangent to $P$ by (a). $E_j|_ q$ is normal to $P$ and the $E_j$ are orthonormal. So $g_{ij}=0$ for $i\le p\lt j$, and $g_{ij}=\delta_{ij}$ for $i,j\ge p+1$.

**(d)** Let $q\in P\cap U_0$ and $v\in\mathbb R^{n-p}$. The geodesic equation for the curve in (c), at $t=0$, is $\sum_{i,j\ge p+1}\Gamma_{ij}^k(q)v^{i-p}v^{j-p}=0$ for all $k$ and all $v$. As $\Gamma_{ij}^k$ is symmetric in $i,j$, by polarization $\Gamma_{ij}^k(q)=0$ for $i,j\ge p+1$.

**(e)** $\partial_ig_{jk}=\langle\nabla_{\partial_i}\partial_j,\partial_k\rangle+\langle\partial_j,\nabla_{\partial_i}\partial_k\rangle=\Gamma_{ij}^lg_{lk}+\Gamma_{ik}^lg_{jl}$. For $i,j,k\ge p+1$ this vanishes at $q$ by (d). $\blacksquare$
