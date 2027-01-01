# Lemma 8.13, unnumbered exercise, line 46

[Source and companion definitions](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch08-s06-on-the-solubility-of-the-autotopism-group.tex#L8-L48)

**Status:** Solved

Write the maps in function notation, with $P(b)=Q(a)=1$, $P(x)=R(xa)$, $Q(y)=R(by)$ and $P(x)Q(y)=R(xy)$. The companion automorphisms are those of Lemma 8.12.

For $n\in N_l$, the identity $(nb)y=n(by)$ gives

```math
R(n(by))=P(nb)Q(y)=n^{\alpha_l}R(by).
```

Since $by$ ranges over $D$, this proves left semilinearity of $R$ over $N_l$.

For $n\in N_m$, the identity $(bn)y=b(ny)$ gives $Q(ny)=R(b(ny))=P(bn)Q(y)=n^{\alpha_m}Q(y)$, proving left semilinearity of $Q$ over $N_m$.

For $n\in N_r$, the already established right semilinearity of $R$ gives $Q(yn)=R(b(yn))=R((by)n)=Q(y)n^{\alpha_r}$. Thus $Q$ is right semilinear over $N_r$. All maps are additive and bijective by the autotopism hypothesis, completing the omitted cases.
