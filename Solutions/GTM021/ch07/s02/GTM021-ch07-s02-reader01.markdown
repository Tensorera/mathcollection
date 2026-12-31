# 7.2 — Closedness of the orthogonal group (unnumbered check)

**Label:** 7.2 (unnumbered check)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch07-s02-some-classical-groups.tex#L14)

**Status:** Solved

For any fixed square matrix $s$ of size $m$, put $H=\{x\in\mathrm{GL}_m:\det x=1,\ x^ts x=s\}$. The defining equations are $\det x-1=0$ and $\sum_{k,l}x_{ki}s_{kl}x_{lj}-s_{ij}=0$ for all $i,j$, so $H$ is closed. It contains the identity. For $x,y\in H$ we have $(xy)^ts(xy)=y^t(x^tsx)y=s$, and multiplying $x^tsx=s$ by $x^{-t}$ and $x^{-1}$ gives $x^{-t}sx^{-1}=s$. Determinants also remain one. Thus $H$ is a closed subgroup.

This applies to the $B_\ell$ and $D_\ell$ conditions in the stated characteristic whenever the blocks have the indicated sizes. The preceding $C_\ell$ line displays $J$ as a fixed two-by-two all-ones matrix, which cannot provide the required nonsingular $\ell$-by-$\ell$ block for general $\ell$. The closed-subgroup calculation does not require nonsingularity and does not identify that printed matrix with a standard nondegenerate form.
