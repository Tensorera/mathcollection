# Chapter 4 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L109-L115) · [Quotient topology](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L76)

**Status:** Solved

Reflexivity and symmetry follow from the pseudometric axioms. If $\sigma(x,y)=\sigma(y,z)=0$, the triangle inequality gives $\sigma(x,z)=0$, proving transitivity. Repeated use of that inequality gives

```math
|\sigma(x,y)-\sigma(x',y')|\le\sigma(x,x')+\sigma(y,y').
```

Consequently the proposed quotient distance is independent of representatives. It inherits symmetry, nonnegativity and the triangle inequality. Its value is zero exactly for equal classes, so it is a metric.

Write $q(x)=[x]$. For every $r>0$, $q^{-1}(B_\rho([x],r))=B_\sigma(x,r)$, proving continuity. Conversely if $q^{-1}(U)$ is open and $[x]\in U$, choose $r>0$ with $B_\sigma(x,r)\subseteq q^{-1}(U)$. Its image is exactly $B_\rho([x],r)$, which therefore lies in $U$. Hence $U$ is metric-open precisely when its inverse image is open, as required.
