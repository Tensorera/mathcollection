# 16.3.1. Theorem (Kalužnin). The subgroups Φ_j.

**Label:** 16.3.1. Theorem (Kalužnin). The subgroups Φ_j.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss03-nilpotent-groups-of-automorphisms.tex#L22)

**Status:** Solved

Each automorphism in $\Phi$ preserves every $G_i$, so it acts on each quotient $G_i/G_{i+j}$. The elements inducing the identity there form the kernel of the action homomorphism. Intersecting these kernels for $0\le i\le r-j$ gives a normal subgroup $\Phi_j$ of $\Phi$.

The definition of the stabilizer gives $\Phi_1=\Phi$. If $\alpha\in\Phi_{j+1}$ and $i<r-j$, then $[G_i,\alpha]\le G_{i+j+1}\le G_{i+j}$. At the remaining index $i=r-j$, use $G_i\le G_{i-1}$ and $[G_{i-1},\alpha]\le G_r=1$. Thus $\Phi_{j+1}\le\Phi_j$, including the endpoint that the shorter range of indices might otherwise omit.

Finally $\Phi_r$ acts trivially on $G_0/G_r=G$, so it is the identity group. There are $r-1$ steps from $\Phi_1$ to $\Phi_r$, explaining the strict class bound once centrality has been proved.
