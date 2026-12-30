# GTM176 · Problem 8-1

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

**(a)** Let $f_i=\partial_if$, $f_{ij}=\partial_i\partial_jf$, $w=\sqrt{1+|\nabla f|^2}$. With $X(u)=(u,f(u))$: $X_i=(e_i,f_i)$, $g_{ij}=\delta_{ij}+f_if_j$, the upward unit normal is $N=\frac1w(-\nabla f,1)$, and $\partial_i\partial_jX=(0,f_{ij})$. So

```math
h_{ij}=\langle\partial_i\partial_jX,N\rangle=\frac{f_{ij}}w,\qquad g^{ij}=\delta^{ij}-\frac{f_if_j}{w^2},
```

(check: $(\delta_{ij}+f_if_j)(\delta_{jk}-f_jf_k/w^2)=\delta_{ik}+f_if_k(1-\frac1{w^2}-\frac{|\nabla f|^2}{w^2})=\delta_{ik}$). The shape operator is

```math
s_j^i=g^{ik}h_{kj}=\frac1w\Big(f_{ij}-\frac{f_i\sum_kf_kf_{kj}}{w^2}\Big).
```

**(b)** $f=|x|^2$: $f_i=2x^i$, $f_{ij}=2\delta_{ij}$, $w^2=1+4|x|^2$. So $s=\frac2w\Big(I-\frac{4xx^T}{w^2}\Big)$. On vectors orthogonal to $x$ the eigenvalue is $\frac2w$; on $x$ it is $\frac2w\Big(1-\frac{4|x|^2}{w^2}\Big)=\frac2{w^3}$. So the principal curvatures at $(x,|x|^2)$ are

```math
\frac2{\sqrt{1+4|x|^2}}\ (\text{multiplicity }n-1),\qquad\frac2{(1+4|x|^2)^{3/2}}\ (\text{multiplicity }1).\qquad\blacksquare
```
