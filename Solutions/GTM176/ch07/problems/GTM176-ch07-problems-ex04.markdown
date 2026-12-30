# GTM176 · Problem 7-4

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

At $p$ the first derivatives of $g_{ij}$ and the Christoffel symbols vanish. So at $p$, by (7.4),

```math
R_{ijkl}=g_{lm}(\partial_i\Gamma_{jk}^m-\partial_j\Gamma_{ik}^m),\qquad g_{lm}\partial_i\Gamma_{jk}^m=\tfrac12\partial_i(\partial_jg_{kl}+\partial_kg_{jl}-\partial_lg_{jk}),
```

the derivatives of $g^{lm}$ not contributing. Hence

```math
R_{ijkl}=\tfrac12\big(\partial_i\partial_jg_{kl}+\partial_i\partial_kg_{jl}-\partial_i\partial_lg_{jk}-\partial_j\partial_ig_{kl}-\partial_j\partial_kg_{il}+\partial_j\partial_lg_{ik}\big),
```

and the first and fourth terms cancel. This is the stated formula. $\blacksquare$
