# §7. The square T and the homomorphism property

**Label:** §7. The square T and the homomorphism property

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s07-the-relation-between-the-fundamental-group-and-the-first-homology-group.tex#L14-L36)

Use square coordinates $(s,t)$. We want the bottom edge to be $f$, the right edge to be $g$, the left edge to be $f\cdot g$, and the top edge to be constant. On the triangular region $s+2t\le1$ the parameter $s+2t$ gives exactly $s$ on the bottom and $2t$ on the left. On the remaining region choose the parameter $(s+2t-1)/(s+1)$, which is zero on the dividing line, one on the top, $t$ on the right and $2t-1$ on the left. This yields

```math
T(s,t)=\begin{cases}f(s+2t)&s+2t\le1,\\g((s+2t-1)/(s+1))&s+2t\ge1.\end{cases}
```

Both parameters lie in $[0,1]$ on their respective regions and the formulas agree along the dividing line by $f(1)=g(0)$. Pasting gives continuity. The oriented boundary is $g-(f\cdot g)+f-c$, where $c$ is constant. In normalized chains $c=0$. Hence $[f\cdot g]=[f]+[g]$, proving that $h_X$ is a homomorphism.
