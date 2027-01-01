# Chapter IV, §11 — Basis expansion over $\Phi(B)\Phi(B')$

**Label:** Chapter IV, §11, verification of the basis expansion over Φ(B)Φ(B′)

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex11-exercises.tex#L221)

**Status:** Solved

Set $K=\Phi(B)$, $L=\Phi(B')$ and $C=K\otimes_\Phi L$, identified with the subalgebra $\Phi(B)\Phi(B')$ of $E\otimes_\Phi P$. The inclusion is injective because the underlying inclusions of vector spaces split by basis extension. Let $u_\alpha$ be a $K$-basis of $E$ and $v_\beta$ an $L$-basis of $P$.

Expand both entries of a pure tensor in these bases. The result is a finite sum of $(u_\alpha\otimes v_\beta)Q_{\alpha\beta}$ with $Q_{\alpha\beta}\in C$, and finite sums of pure tensors give the required spanning assertion. For uniqueness choose the coordinate maps $f_\alpha:E\to K$ and $g_\beta:P\to L$. The map $f_\alpha\otimes g_\beta$ is $C$-linear by their respective $K$- and $L$-linearity. Applied to a purported zero sum it gives $Q_{\alpha\beta}=0$. Thus these products form a free $C$-basis.

In particular, if $c\in C$ annihilates a nonzero sum, then $cQ_{\alpha\beta}=0$ for every coefficient and at least one coefficient is nonzero. Since $C$ is a domain by the earlier fraction description, this forces $c=0$. This is the zero-divisor implication needed in the text.
