# Theorem 10.2, observations (a) and (b)

**Label:** Theorem 10.2, observations (a) and (b)

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s10-the-existence-theorem-for-covering-spaces.tex#L69) · [Basic sets](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s10-the-existence-theorem-for-covering-spaces.tex#L63)

**Status:** Solved

A basic set $U$ is open and arcwise connected, and every loop in $U$ contracts in $X$. Consequently any two paths in $U$ with the same endpoints represent the same path class in $X$, by concatenating the first with the reverse of the second.

**(a)** Write $x=p(\alpha)$. For every $y\in U$ choose a path $b$ in $U$ from $x$ to $y$. Its class gives $\alpha[b]\in(\alpha,U)$ over $y$, proving surjectivity. Another such path has the same class in $X$ by the preceding observation. Thus there is exactly one element over each $y$, proving injectivity.

**(b)** Fix $x\in U$. Given $\gamma$ over $y\in U$, choose a path $c$ in $U$ from $y$ to $x$. Then $\alpha=\gamma[c]$ ends at $x$ and $\gamma=\alpha[\bar c]\in(\alpha,U)$. This proves the union assertion. If $\alpha[b]=\beta[d]$ lies in two of the displayed sets, then $b,d$ are paths in $U$ from $x$ to the same endpoint. They represent the same class, and cancellation gives $\alpha=\beta$. Thus distinct sets are disjoint.
