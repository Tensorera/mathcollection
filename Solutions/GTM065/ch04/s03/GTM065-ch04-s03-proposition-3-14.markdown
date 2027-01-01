# Proposition 3.14 — canonical scalar symbol

**Label:** Proposition 3.14 — canonical scalar symbol

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L436)

Fix a point in the intersection of two coordinate charts and shrink to a relatively compact common input neighborhood. In either chart the local symbol is independent of the representing operator on this neighborhood. Indeed testing on $a(z)e^{it z\cdot\xi}$ with $a=1$ near the point, multiplying the output there by $t^{-m}e^{-it x\cdot\xi}$ and passing to the limit recovers $\sigma_m(p)(x,\xi)$. Fourier translation and the bound $t^{-m}|p(x,t\xi+\eta)|\le C_\xi(1+|\eta|)^{|m|}$ justify the limit against the rapidly decreasing $\hat a$.

For the coordinate transition $x=F(y)$, the localized coordinate theorem gives $\sigma_m(q)(y,\eta)=\sigma_m(p)(F(y),DF(y)^{-t}\eta)$. A covector whose $y$ coordinates are $\eta$ has exactly these $x$ coordinates, since $\eta=DF(y)^t\xi$. Thus the local functions agree on the same point of the punctured cotangent bundle and glue globally. Lemma 3.2 gives smoothness and degree-$m$ homogeneity. The limit or the oscillatory test is linear in the operator, proving canonicity and linearity.
