# Chapter 5 · Line integral functional and inequality (7)

**Label:** Moreover, it is readily established that if $\alpha$ is a rectifiable arc in C with range $W$, then the mapping

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L490-L500) · [Riemann sums and Proposition 5.3](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L461-L474)

**Status:** Solved

For a fixed tagged partition $P$, write $S_P(f)=\sum_i f(\zeta_i)(\alpha(t_i)-\alpha(t_{i-1}))$. Distributivity gives $S_P(af+bg)=aS_P(f)+bS_P(g)$ for complex scalars $a,b$. Taking the Riemann-sum limits supplied by Proposition 5.3 proves complex linearity of the integral on $\mathcal C(W)$.

The range $W$ is compact as the continuous image of a compact interval, so $M=\max_{\zeta\in W}|f(\zeta)|$ exists. For every such partition,

```math
|S_P(f)|\le M\sum_i|\alpha(t_i)-\alpha(t_{i-1})|\le M L(\alpha).
```

The second inequality follows from the definition of total variation. Passing to the limit proves (7), including the case of a constant arc, for which the variation and every sum vanish.
