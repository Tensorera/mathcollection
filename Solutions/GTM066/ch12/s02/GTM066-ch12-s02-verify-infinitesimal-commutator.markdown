# Section 12.2, Infinitesimal commutator verification

**Label:** Section 12.2, Infinitesimal commutator verification

**Source:** [Computation of Lie Algebras, line 18](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch12-s02-computation-of-lie-algebras.tex#L18)

**Status:** Solved

Use $R=k[u,v]/(u^2,v^2)$ and write $*$ for convolution on linear maps $A\to R$. Its unit is the counit $\varepsilon$, followed by $k\to R$. If $d_i$ are $\varepsilon$-derivations then $g_1=\varepsilon+ud_1$ and $g_2=\varepsilon+vd_2$ are algebra maps because the quadratic error in each multiplicativity equation is zero. Bilinearity gives

```math
\begin{aligned}
g_1*g_2&=\varepsilon+ud_1+vd_2+uv(d_1*d_2),\\
g_2*g_1&=\varepsilon+ud_1+vd_2+uv(d_2*d_1).
\end{aligned}
```

Multiplication of $g_2*g_1$ on the left by $\varepsilon+uv(d_1*d_2-d_2*d_1)$ introduces only the displayed difference of the $uv$ terms, since $u^2=v^2=0$. Hence the commutator is $\varepsilon+uv[d_1,d_2]$, where $[d_1,d_2]=(d_1\otimes d_2-d_2\otimes d_1)\Delta$.

For the invariant operators $D_i=(1\otimes d_i)\Delta$, coassociativity gives $D_1D_2=(1\otimes(d_1*d_2))\Delta$ and the reversed formula. Thus the tangent bracket agrees with the operator bracket. The inclusion $k[\tau]/(\tau^2)\to R$ sending $\tau$ to $uv$ is injective, since $1,uv$ are linearly independent. The commutator therefore comes from the unique tangent point $\varepsilon+\tau[d_1,d_2]$, establishing the functorial description.
