# GTM060 · App. 1 G, 4

- **Statement:** [back01-ss07-g-covariant-differentiation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss07-g-covariant-differentiation.tex)
- **Status:** Solved
- **Statement issue:** the block of the problem breaks off after the formula for $ds^2$; the rest of the statement (the formula for $\nabla_{e_i}e_j$ through $\Gamma_{ij}^k$) stands in the text after it. We prove that formula

Let $e_i=\partial/\partial x_i$ be the coordinate fields, $g_{ij}=\langle e_i,e_j\rangle$, and define $\Gamma^k_{ij}$ by $\nabla_{e_i}e_j=\sum_k\Gamma^k_{ij}e_k$. Put $\Gamma_{ij,l}=\langle\nabla_{e_i}e_j,e_l\rangle=\sum_k\Gamma_{ij}^kg_{kl}$.

By property 4 of Problem 1 and $[e_i,e_j]=0$, $\Gamma_{ij,l}=\Gamma_{ji,l}$. By property 3,

```math
\partial_ig_{jl}=\Gamma_{ij,l}+\Gamma_{il,j},\qquad\partial_jg_{il}=\Gamma_{ji,l}+\Gamma_{jl,i},\qquad\partial_lg_{ij}=\Gamma_{li,j}+\Gamma_{lj,i}.
```

Add the first two and subtract the third. By the symmetry in the first two indices, $\Gamma_{il,j}-\Gamma_{li,j}=0$, $\Gamma_{jl,i}-\Gamma_{lj,i}=0$, and

```math
\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij}=2\Gamma_{ij,l}.
```

Multiplying by the inverse matrix $(g^{lk})$ and summing over $l$,

```math
\Gamma^k_{ij}=\sum_l\tfrac12\big(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij}\big)g^{lk}.
```

With properties 1 and 2, for $\xi=\sum\xi_ie_i$, $v=\sum v_je_j$: $\nabla_\xi v=\sum_k\Big(\sum_i\xi_i\partial_iv_k+\sum_{i,j}\Gamma^k_{ij}\xi_iv_j\Big)e_k$.

By Problem 2, $\Omega(e_i,e_j)e_k=-\nabla_{e_i}\nabla_{e_j}e_k+\nabla_{e_j}\nabla_{e_i}e_k$, so

```math
R_{ijkl}=\langle\Omega(e_i,e_j)e_k,e_l\rangle=\sum_mg_{ml}\Big(\partial_j\Gamma^m_{ik}-\partial_i\Gamma^m_{jk}+\sum_p\big(\Gamma^p_{ik}\Gamma^m_{jp}-\Gamma^p_{jk}\Gamma^m_{ip}\big)\Big).\qquad\blacksquare
```
