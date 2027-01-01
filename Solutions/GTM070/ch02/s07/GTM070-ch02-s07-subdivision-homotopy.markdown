# §7. Formulas (7.4) and (7.3)

**Label:** §7. Formulas (7.4) and (7.3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch02-s07-the-subdivision-of-singular-cubes-and-the-proof-of-theorem-6-3.tex#L117-L215)

Write $s=x_{n+1}$. The displayed functions satisfy $\eta_i(x,0)=(x+i)/2$, $\eta_0(x,1)=x$, $\eta_1(x,1)=1$, $\eta_0(0,s)=0$, $\eta_1(1,s)=1$ and $\eta_0(1,s)=\eta_1(0,s)=1/(2-s)$. These evaluations give (f.1)–(f.4) directly. In particular a 1 in the vertex at $s=1$ forces independence of the corresponding variable. Ignored variables of $T$ also remain ignored in $G_eT$.

For $\Phi_n=(-1)^{n+1}\sum_eG_e$, the last face pair has total prefactor $(-1)^{n+1}(-1)^{n+1}=1$. It contributes $\operatorname{Sd}_nT-T$ modulo degeneracies. In coordinate $j\le n$ the inside faces cancel in pairs by (f.3). The remaining outside faces contribute

```math
(-1)^{n+1}\sum_{j=1}^n(-1)^j\sum_{e'}G_{e'}(A_jT-B_jT)=-\Phi_{n-1}\partial T
```

for $n\ge2$. For $n=1$ the two outside faces are constant and $\Phi_0=0$. For $n=0$ subdivision is the identity. This proves (7.4) with degenerate remainder and hence (7.3) on normalized chains.

**Source defect.** The range stated after the formulas for $\eta_0,\eta_1$ is wrong for $\eta_0$. Indeed $\eta_0(1,1)=1$ and $\eta_0(x,1)=x$ gives its full range $[0,1]$. The interval $[0,1/2]$ is its range on the bottom edge. The face computations use the displayed formulas.
