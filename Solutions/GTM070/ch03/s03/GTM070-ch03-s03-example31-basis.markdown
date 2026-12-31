# Example 3.1. The four cycles and the integral basis

**Label:** Example 3.1. The four cycles and the integral basis

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s03-homology-of-finite-graphs.tex#L128-L186)

Write $d_i=\partial_*e_i$. The incidence formulas give $d_1-d_6=d_4-d_2$, $d_2-d_4=d_5-d_8$, $d_3-d_5=d_9-d_6$ and $d_7-d_2=d_3-d_5$. Thus each displayed $z_i$ has zero boundary.

The nine elements $e_1,\ldots,e_5,z_1,\ldots,z_4$ generate the original edge lattice, since

```math
\begin{aligned}
e_6&=e_1+e_2-e_4-z_1,\\
e_7&=z_4+e_2-e_5+e_3,\\
e_8&=z_2-e_2+e_4+e_5,\\
e_9&=e_3-e_5+e_6-z_3.
\end{aligned}
```

These integral substitutions are reversible, so the nine generators form a basis. In particular the four cycles are independent. The first five edges form the path $v_1,v_4,v_2,v_5,v_3,v_6$ in the underlying graph. A chain on this path with zero boundary has coefficient zero on its first edge by examining its endpoint, and induction along the path forces every coefficient to vanish. Expanding a cycle in the new basis thus leaves only its $z_i$ terms. They constitute an integral basis of $H_1(X)$. The cokernel identifies all six vertices, giving $H_0(X)=\mathbf Z$.
