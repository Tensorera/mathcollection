# GTM176 · Problem 5-14

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

**(a)** $\mathop{\mathrm{tr}}(\nabla X)$ is the trace of the endomorphism $Y\mapsto\nabla_YX$, a scalar function defined without coordinates; in any local frame it is $X^i{}_ {;i}$. Let $p\in M$ and take normal coordinates centered at $p$. At $p$: $\Gamma_{ij}^k=0$, so $X^i{}_ {;i}=\partial_iX^i$. By Proposition 2.46 at $p$

```math
\mathop{\mathrm{div}}X=\frac1{\sqrt{\det g}}\partial_i(X^i\sqrt{\det g})=\partial_iX^i+X^i\,\partial_i\log\sqrt{\det g}=\partial_iX^i,
```

because $\partial_kg_{ij}(p)=0$, so $\partial_i\det g(p)=0$. So $\mathop{\mathrm{div}}X=\mathop{\mathrm{tr}}(\nabla X)$ at every $p$.

**(b)** $\Delta u=\mathop{\mathrm{div}}(\mathop{\mathrm{grad}}u)=\mathop{\mathrm{tr}}(\nabla(\mathop{\mathrm{grad}}u))$. $\mathop{\mathrm{grad}}u=(\nabla u)^\sharp$, and the musical isomorphisms commute with $\nabla$ (Proposition 5.17): $\nabla(\mathop{\mathrm{grad}}u)=(\nabla^2u)^\sharp$, with components $u^i{}_ {;j}=g^{ik}u_{;kj}$. The trace is $u^i{}_ {;i}=g^{ik}u_{;ki}=\mathop{\mathrm{tr}}_ g(\nabla^2u)$. $\blacksquare$
