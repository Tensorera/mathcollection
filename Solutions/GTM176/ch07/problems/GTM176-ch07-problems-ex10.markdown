# GTM176 · Problem 7-10

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

The Cotton tensor is $C=-DP$, in components $C_{ijk}=P_{ij;k}-P_{ik;j}$. Let $f_i=f_{;i}$, $f_{ij}=f_{;ij}$, $|df|^2=f_mf^m$ (in the pseudo-Riemannian case $\langle df,df\rangle$). By (7.47)

```math
\widetilde P_{ij}=P_{ij}-f_{ij}+f_if_j-\tfrac12|df|^2g_{ij}.
```

**The connections.** $\widetilde\nabla_XY=\nabla_XY+(Xf)Y+(Yf)X-\langle X,Y\rangle\mathop{\mathrm{grad}}f$ (from the formula for the Christoffel symbols). So for a symmetric 2-tensor $T$, denoting by $|$ the covariant derivative for $\widetilde g$,

```math
T_{ij|k}=T_{ij;k}-S^m_{ki}T_{mj}-S^m_{kj}T_{im},\qquad S^m_{ki}=f_k\delta^m_i+f_i\delta^m_k-g_{ki}f^m .
```

The last term is symmetric in $j,k$, so it cancels in the antisymmetrization, and

```math
T_{ij|k}-T_{ik|j}=T_{ij;k}-T_{ik;j}-f_kT_{ij}+f_jT_{ik}+g_{ik}f^mT_{mj}-g_{ij}f^mT_{mk}.\qquad(*)
```

Apply this to $T=\widetilde P$.

**First part:** $\widetilde P_{ij;k}-\widetilde P_{ik;j}$. By the Ricci identity (7.21), $f_{i;jk}-f_{i;kj}=R_{jki}{}^mf_m$, so

```math
\widetilde P_{ij;k}-\widetilde P_{ik;j}=C_{ijk}-R_{jkim}f^m+f_{ik}f_j-f_{ij}f_k-f^mf_{mk}g_{ij}+f^mf_{mj}g_{ik}.
```

**Second part:** the other terms in $(\ast )$ are

```math
-f_k\widetilde P_{ij}+f_j\widetilde P_{ik}+g_{ik}f^m\widetilde P_{mj}-g_{ij}f^m\widetilde P_{mk}.
```

Insert the expression for $\widetilde P$. The terms with second derivatives of $f$ are $f_kf_{ij}-f_jf_{ik}-g_{ik}f^mf_{mj}+g_{ij}f^mf_{mk}$, which cancel those in the first part. The terms of third order in $df$ are

```math
-f_kf_if_j+f_jf_if_k+|df|^2\big(\tfrac12f_kg_{ij}-\tfrac12f_jg_{ik}+g_{ik}f_j-\tfrac12g_{ik}f_j-g_{ij}f_k+\tfrac12g_{ij}f_k\big)=0 .
```

What remains is

```math
\widetilde C_{ijk}=C_{ijk}-R_{jkim}f^m-f_kP_{ij}+f_jP_{ik}+g_{ik}f^mP_{mj}-g_{ij}f^mP_{mk}.
```

**Dimension 3.** The Weyl tensor vanishes (Corollary 7.26), so $Rm=P\odot g$:

```math
R_{jkim}=P_{jm}g_{ki}+P_{ki}g_{jm}-P_{ji}g_{km}-P_{km}g_{ji},\qquad R_{jkim}f^m=f^mP_{jm}g_{ik}+P_{ik}f_j-P_{ij}f_k-f^mP_{km}g_{ij}.
```

So all the additional terms cancel, and $\widetilde C=C$. $\blacksquare$
