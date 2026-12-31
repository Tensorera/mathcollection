# Chapter V, §10, verification of the projection identities for E_k

**Label:** Chapter V, §10, verification of the projection identities for E_k

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch10-alternate-scalar-products.tex#L17)

**Status:** Solved

Use $g(u_j,v_i)=\delta_{ji}$, $g(v_j,u_i)=-\delta_{ji}$ and zero products within each family. The definition $xE_k=\sum_j(g(x,v_j)u_j-g(x,u_j)v_j)$ then gives

```math
\begin{aligned}
 g(xE_k,u_i)&=-\sum_jg(x,u_j)(-\delta_{ji})=g(x,u_i),\\
 g(xE_k,v_i)&=\sum_jg(x,v_j)\delta_{ji}=g(x,v_i).
\end{aligned}
```

The same defining formula gives $u_iE_k=u_i$ and $v_iE_k=v_i$. Thus $E_k$ has image $S_k$ and fixes it, proving idempotence. Subtracting the two pairing identities from those for $x$ gives $x(I-E_k)\in S_k^\perp$. Conversely any $x\in S_k^\perp$ has $xE_k=0$ by the formula and hence $x=x(I-E_k)$. This identifies the complementary summand exactly.
