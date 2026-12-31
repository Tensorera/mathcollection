# Theorem 5.21

**Label:** Theorem 5.21

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L26-L50)

Write $\alpha_N=\bigvee_{j=-N}^N T^{-j}\alpha$. Its members are intersections of the corresponding open sets, and it is a finite open cover. In line 26 the second member of a join is chosen from $\beta$.

Suppose the diameters do not tend uniformly to zero. For arbitrarily large $N$ choose points $x_N,y_N$ in one member of $\alpha_N$ with $d(x_N,y_N)\ge\epsilon/2$ for some fixed $\epsilon>0$. Compactness gives a subsequence of pairs converging to $(x,y)$ with $d(x,y)\ge\epsilon/2$. For each fixed integer $j$, eventually $|j|\le N$. Since $\alpha$ is finite, there is a member $A_j$ containing both $T^jx_N,T^jy_N$ along an infinite subsequence. Continuity gives $T^jx,T^jy\in\overline{A_j}$. The choices can be made separately for every $j$ because the limiting pair is fixed. Thus both points belong to $\bigcap_{j\in\mathbb Z}T^{-j}\overline{A_j}$, contradicting the generator property.

Conversely, for fixed $N$ take a Lebesgue number $\epsilon>0$ of $\alpha_N$. The two-point set $\{x,y\}$ has diameter less than $\epsilon$ whenever $d(x,y)<\epsilon$, so it lies in one member of this join. This is precisely the second assertion. The two statements show that members of the finite joins form a neighborhood basis as the window grows.
