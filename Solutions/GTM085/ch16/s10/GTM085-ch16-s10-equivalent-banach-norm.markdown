# 16.10.1 (an equivalent Banach norm)

**Label:** 16.10.1 (an equivalent Banach norm)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s10-multipliers-of-weak-type-p-p.tex#L25)

For $1<p<\infty$ define $N_p(f)=\sup_{m(E)>0}m(E)^{-1/p'}\int_E|f|\,dm$. This is a norm by the integral triangle inequality. Taking $E=\{|f|>t\}$ gives $W_p(f)\leq N_p(f)$. Conversely let $B=W_p(f)$ and $s=m(E)$. Then

$$\int_E|f|\,dm\leq\int_0^\infty\min(s,B^pt^{-p})\,dt=\frac p{p-1}Bs^{1-1/p},$$

where the split is at $Bs^{-1/p}$. This gives the claimed upper bound.

If $f_j$ is Cauchy in $N_p$, taking $E$ equal to the whole circle makes it Cauchy in $L^1$. Let $f$ be its $L^1$ limit. For $j,k$ sufficiently large, $\int_E|f_j-f_k|\leq\varepsilon m(E)^{1/p'}$ for all $E$. Let $k\to\infty$ using $L^1$ convergence and then take the supremum to obtain $N_p(f_j-f)\leq\varepsilon$. Thus the space is complete. This norm equivalence requires $p>1$.
