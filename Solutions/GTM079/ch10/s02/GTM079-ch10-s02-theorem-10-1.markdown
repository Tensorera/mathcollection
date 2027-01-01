# Theorem 10.1 (Subadditive Ergodic Theorem)

**Label:** Theorem 10.1 (Subadditive Ergodic Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L28-L42)

Discard the null set where any of the countably many inequalities or their forward translates fail. Put $u=f_1^+$, $F_n=f_n-\sum_{j=0}^{n-1}u\circ T^j$. Then $F_n\leq0$ and the sequence is subadditive. Write $g_n=-F_n\geq0$, allowing infinity. It is superadditive. We prove the corresponding assertion for $g_n$.

Set $g=\limsup_n g_n/n$. Superadditivity gives $g_{n+1}(x)\geq g_n(Tx)$, hence $g\geq g\circ T$. These two extended nonnegative functions have the same distribution. Applying a bounded strictly increasing function, for instance $t/(1+t)$ extended at infinity, shows that they agree almost everywhere. We may work on a forward invariant conull set where this equality holds for all iterates.

Fix $L>0$ and $a>0$ and let $h=(\min(g,L)-a)^+$. This bounded function is invariant. For each $K$ let $G_K$ consist of points admitting some $1\leq j\leq K$ with $g_j\geq jh$. The sets increase to a conull set by the definition of limsup, including the case $h=0$.

Partition an orbit segment of length $n$ greedily. At a current position with at least $K$ observations remaining, if the current point belongs to $G_K$, use a witnessing block of length at most $K$. Otherwise take a single observation. Discard the final fewer than $K$ observations. Superadditivity and nonnegativity give

$$g_n(x)\geq nh(x)-L\left(K+\sum_{i=0}^{n-1}\mathbf1_{G_K^c}(T^ix)\right).$$

Birkhoff's theorem applied to the indicators gives $\liminf_n g_n/n\geq h-L\mathbb E(\mathbf1_{G_K^c}\mid\mathcal I)$ almost everywhere, with $\mathcal I$ the invariant sigma-algebra. The conditional expectations decrease to zero as $K\to\infty$. Taking countably many $L\to\infty$ and $a\downarrow0$ proves $\liminf_n g_n/n\geq g$. Thus the limit exists.

Integrating the greedy estimate and letting $n\to\infty$, then $K\to\infty$, gives $\liminf_n n^{-1}\int g_n\,dm\geq\int h\,dm$. Let $L\to\infty$ and $a\downarrow0$ to obtain a lower bound $\int g\,dm$. For the opposite bound fix $q$. Superadditivity gives $g_{lq}\geq\sum_{j=0}^{l-1}g_q\circ T^{jq}$. Replace $g_q$ on the right by $g_q\wedge R$ and apply Birkhoff to $T^q$. Integration of the resulting pointwise lower bound for $g$ yields $\int g\,dm\geq q^{-1}\int(g_q\wedge R)\,dm$. Let $R\to\infty$ and take the supremum over $q$. Hence the integrals divided by $n$ converge to $\int g\,dm=\sup_q q^{-1}\int g_q\,dm$.

Finally Birkhoff gives $n^{-1}\sum_{j<n}u\circ T^j\to u_*$ with $u_*$ invariant, integrable and of integral $\int u$. Returning to $f_n$ proves convergence to $f=u_*-g$. It is invariant, measurable and satisfies $f^+\leq u_*$. Subtracting the integral formulas gives $\lim_n n^{-1}\int f_n\,dm=\inf_n n^{-1}\int f_n\,dm=\int f\,dm$, with $-\infty$ permitted.
