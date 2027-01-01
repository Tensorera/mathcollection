# 16.5.1 (characterization of V∞)

**Label:** 16.5.1 (characterization of V∞)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L18)

If $\Phi$ has a periodic representative of bounded variation, then for any fixed $x$ the intervals with endpoints $x-b_k,x-a_k$ are nonoverlapping in an interval of length $2\pi$. Hence the absolute value of the sum in (16.5.1) is bounded by the total variation of that representative. Thus $\Phi\in V_\infty$.

Conversely, let $B$ be the supremum in (16.5.1) and put $u_N=F_N*\Phi$ for the Fejér kernels. Convolution with $F_N$ contracts the supremum norm and commutes with translations, so the same bound holds for $u_N$. The sums are continuous, so their bounds hold at each point. Given any partition of an interval of length $2\pi$, write $d_j$ for successive increments of $u_N$ on that partition. By reflection of the partition and evaluation at zero, the sum of the $d_j$ over any subset has modulus at most $B$.

Separate the positive and negative real increments to get $\sum_j|\Re d_j|\leq2B$. The imaginary increments likewise give $\sum_j|\Im d_j|\leq2B$. Thus $\operatorname{Var}(u_N)\leq4B$ uniformly. Since $u_N\to\Phi$ in $L^1$, their distributional derivatives converge to $D\Phi$. These derivatives are uniformly bounded measures, so a weak-star cluster point represents $D\Phi$ by a finite measure. The bounded-variation characterization then gives the required representative.
