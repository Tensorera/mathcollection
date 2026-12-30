# GTM176 · Problem 10-11

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

If $V$ is a Jacobi field, it is smooth, all jumps $\Delta_iD_tV$ are zero and $D_t^2V+R(V,\gamma')\gamma'=0$, so (10.24) gives $I(V,W)=0$ for all proper $W$.

Conversely let $I(V,W)=0$ for all proper normal piecewise smooth $W$, and let $(a_0,\dots,a_k)$ be an admissible partition for $V$. The field $Z=D_t^2V+R(V,\gamma')\gamma'$ is normal on each $[a_{i-1},a_i]$. Take $W=\varphi Z$ with a smooth bump function $\varphi\gt 0$ on $(a_{i-1},a_i)$, zero elsewhere. By (10.24) $0=-\int\varphi|Z|^2dt$, so $Z=0$ on each subinterval. Next take $W$ normal and smooth with $W(a_i)=\Delta_iD_tV$ for $1\le i\le k-1$ and $W=0$ at the ends ($\Delta_iD_tV$ is normal): $0=-\sum_i|\Delta_iD_tV|^2$. So $D_tV$ is continuous. On both sides of $a_i$, $V$ is a Jacobi field with the same values of $V$ and $D_tV$ at $a_i$, so by Proposition 10.2 it is the restriction of one Jacobi field. So $V$ is a Jacobi field on $[a,b]$. $\blacksquare$
