# Lemma 7.17 (i)

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch07-s09-theorems-of-bertini.tex#L44)

**Label:** Lemma 7.17 (i)

**Status:** Solved

Suppose $k$ is algebraically closed in $K$ and $z\in K(t)$ is algebraic over $k(t)$. Embed $K(t)$ into $K((t))$ by expansion at zero. We first show that every coefficient of the Laurent expansion of $z$ belongs to $k$.

For a nonzero algebraic Laurent series $w$ of order $r$, put $v=t^{-r}w$, which is algebraic over $k(t)$ and has order zero. Choose a polynomial relation $\sum_j a_j(t)v^j=0$ with $a_j\in k[t]$, dividing out their common power of $t$ so at least one has nonzero constant term. Taking constant coefficients gives a nonzero polynomial over $k$ annihilating the constant coefficient of $v$. The latter lies in $K$, hence in $k$. Subtract the corresponding leading term of $w$ and repeat. All subsequent remainders are algebraic, so this argument gives $z\in k((t))$.

Finally $K(t)\cap k((t))=k(t)$. To see this, write $z=P/Q$ with $P,Q\in K[t]$, $Q\ne0$, and expand their finitely many coefficients in a common $k$-linearly independent family $e_1,\ldots,e_h\in K$. Then $P=\sum e_iP_i$, $Q=\sum e_iQ_i$ for polynomials over $k$. From $Qz=P$, coefficientwise independence gives $Q_iz=P_i$ in $k((t))$ for every $i$. Some $Q_i$ is nonzero, so $z=P_i/Q_i\in k(t)$. The case $z=0$ is immediate.
