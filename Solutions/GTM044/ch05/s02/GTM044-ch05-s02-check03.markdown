# Chapter V, §2 — Continuity in the valuation topology

**Label:** §2, continuity in the valuation topology

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L234) · [Neighborhood basis](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L226)

**Status:** Solved

If $a,b\in R$ and $u,v\in\mathfrak m^N$, then $(a+u)+(b+v)-(a+b)=u+v\in\mathfrak m^N$. Also

```math
(a+u)(b+v)-ab=av+bu+uv\in\mathfrak m^N.
```

Thus the product of the two chosen neighborhoods is contained in the desired target neighborhood, proving continuity of both operations. Negation also preserves every neighborhood radius.

The equality asserted for the product of cosets immediately before line 234 is generally false for setwise multiplication. With $a=b=0$ and $n=m=1$, the products lie in $\mathfrak m^2$, strictly smaller than $\mathfrak m$ in a discrete valuation ring. The inclusion proved above suffices.

On $K$ extend the neighborhoods to $a+\mathfrak m^N$. With $v(0)=+\infty$, take $M$ large enough that $M\ge N$, $M+v(a)\ge N$, $M+v(b)\ge N$ and $2M\ge N$. The same product expansion for increments of order at least $M$ proves continuity for arbitrary field elements. If $a\ne0$ and $v(u)>v(a)$, then $v(a+u)=v(a)$ and $v((a+u)^{-1}-a^{-1})=v(u)-2v(a)$. This proves continuity of inversion on $K^*$ as well.
