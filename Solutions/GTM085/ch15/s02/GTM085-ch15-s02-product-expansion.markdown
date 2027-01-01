# 15.2.2 (Riesz product expansion)

**Label:** 15.2.2 (Riesz product expansion)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L37-L100)

The distributive law gives $\prod_{r=1}^N\sum_{u\in B}F(r,u)=\sum_{w:\{1,\ldots,N\}\to B}\prod_{r=1}^NF(r,w(r))$. Indeed multiplying the identity for $N-1$ by the last sum appends one independent choice $w(N)$ to each earlier selection, proving the formula by induction.

For $B=\{-1,0,1\}$ and even data the term selected by $w$ is $\prod_r\phi(n_r)^{|w(r)|}\exp(ix\sum_rw(r)n_r)$. The number of nonzero choices is $s=\sum_r|w(r)|$. The zero choice gives one. The singleton choices give $\sum_r\phi(n_r)(e^{in_rx}+e^{-in_rx})$. Grouping the remaining terms by $s$ and their integer frequency $n$ gives

```math
c_N(n)=\sum_{s=2}^N\sum_{w\in W(s,n)}\prod_r\phi(n_r)^{|w(r)|},\qquad |c_N(n)|\leq\sum_{s=2}^Nb^s\#W(s,n).
```

All expansions are finite, so grouping causes no convergence issue. The symbol $\psi$ at line 50 denotes the same coefficient data called $\phi$ in the surrounding formulas.
