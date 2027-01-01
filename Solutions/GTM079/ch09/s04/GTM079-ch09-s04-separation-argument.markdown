# §9.4 Separation of closed convex sets

**Label:** §9.4 Separation of closed convex sets

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s04-pressure-determines-m-x-t.tex#L28)

For nonempty disjoint closed convex $K_1,K_2$ with $K_1$ compact, the difference $D=K_2-K_1$ is closed. Indeed from a convergent net of differences extract a subnet whose $K_1$ terms converge by compactness. The corresponding $K_2$ terms then converge to a member of $K_2$. Also $D$ is convex and excludes zero. Choose a convex open neighborhood $U$ of zero disjoint from $D$. Hahn–Banach separation of $U$ and $D$ gives a nonzero continuous real linear functional $F$ with $\sup_UF\leq\inf_DF$. Since $U$ is a neighborhood of zero, $\sup_UF>0$, proving $F(y)>F(x)$ for $x\in K_1,y\in K_2$.

In the application a continuous linear functional on $C(X,\mathbb R)^*$ with its weak-star topology depends on finitely many evaluations. Indeed continuity bounds it on a neighborhood specified by finitely many test functions, so it vanishes on their common kernel by scaling. It is a linear combination of those evaluations, hence evaluation at one continuous function. On the product with $\mathbb R$ the general functional is consequently $(\mu,t)\mapsto\int f\,d\mu+ct$.
