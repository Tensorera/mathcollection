# §9.1 Remarks (17)

**Label:** §9.1 Remarks (17)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-remarks.tex#L4)

The literal formula uses $x$ as both point and cover and leaves $v$ unbound. Definition 9.7 and the proof of Theorem 9.4(i) indicate that the converted variables $x$ for the cover and $v$ for the second argument of $f$ should be $\alpha$ and $y$. The stated strict inequality in distance need not control pairs realizing the cover diameter. On a discrete two-point space of distance one take $\alpha=\{X\}$, $T$ the identity, and potential values $0,2\delta$ with $\delta>0$. The mesh is one, so only equal points pass the strict test. Every join is again $\{X\}$, whose only subcover has weight given by the supremum or infimum of $e^{nf}$ on $X$. Thus $p_n=e^{2n\delta}$ and $q_n=1$.

Since $e^{2n\delta}>e^{n\delta}$, correcting the variables alone leaves a false assertion.

With the corrected hypothesis $|f(x)-f(y)|\leq\delta$ whenever $d(x,y)\leq\operatorname{diam}(\alpha)$, any two points of a nonempty $B=\bigcap_{i=0}^{n-1}T^{-i}A_i$ with $A_i\in\alpha$ have their $i$th images in the same $A_i$. Summing the $n$ bounds shows that $B$ has oscillation of $S_nf$ at most $n\delta$. Therefore $\sup_B e^{S_nf}\leq e^{n\delta}\inf_Be^{S_nf}$. Sum over the same finite subcover and take infima to obtain $p_n\leq e^{n\delta}q_n$. This always holds with $\delta$ chosen as the closed-ball modulus of continuity at the mesh.
