# GTM036 · 18G

- **Statement:** [ch05-ex03-problems.tex · 18G](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex03-problems.tex)
- **Status:** Solved

Write $D_U=(A\cap U^\circ)_\circ$ for the prepolar in $E$, taking closed convex balanced neighborhoods directed by shrinking. Empty $A$ is trivial.

(a) The trace is weak-star closed by assumption, so $D_U^\circ=A\cap U^\circ$ by bipolarity. For $V,W\subset U$, the closed disk hull of $D_V\cup U$ has polar $A\cap U^\circ$ and thus equals $D_U$. Consequently
```math
D_W\subset D_U\subset\overline{D_V+U}\subset D_V+2U.
```
This gives a decreasing Hausdorff Cauchy net, converging by hypercompleteness to $D=\bigcap D_U=A_\circ$ by 13F and coverage by polars. For $f\in D^\circ$ choose $U$ with $f\in U^\circ$. For every $\epsilon>0$ a late $D_V$ lies in $D+\epsilon U$, hence $f/(1+\epsilon)\in D_V^\circ\subset A$. These scaled points also belong to $U^\circ$, so trace closedness gives $f\in A$. Thus $A=D^\circ$ is closed.

(b) Given decreasing Cauchy disks $C_i$, let $B=\bigcup C_i^\circ$, a disk, and $H=\bigcap_{r>1}rB$. For each $U$ and $\epsilon>0$ choose $i$ such that $C_i\subset C_j+\epsilon U$ for all $j$, by Cauchyness and using a common later index. Hence $B\cap U^\circ\subset(1+\epsilon)C_i^\circ$. Its weak-star closure lies in $H$ by varying $\epsilon$. Conversely each member of $H\cap U^\circ$ is approximated by its contractions in $B\cap U^\circ$. This proves trace closedness, sufficient for every equicontinuous subset by containment. Thus by hypothesis $H$ is closed and equals $D^\circ$ for $D=B_\circ=\bigcap C_i$ by bipolarity and radial approximation.

Choose $i$ with $C_i\subset C_j+U$ for all $j$. For $f\in(D+U)^\circ$ let $m,n$ be its absolute suprema on $D,U$. By 16B $m+n\le1$. For every $s>m$, $f/s\in B$ since one may first divide by an intermediate positive number above $m$ to enter $H$ and contract further. Hence on some $C_j$ the bound is $s$, giving bound $s+n$ on $C_i$. Let $s\downarrow m$. Bipolarity gives $C_i\subset\overline{D+U}\subset D+2U$. By decrease this proves convergence, sufficient by 13F.
