# Theorem 2.1, proof (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s02-normal-points-on-schemes.tex#L68) · [Statement](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s02-normal-points-on-schemes.tex#L32)

**Label:** Theorem 2.1, proof (3)

**Status:** Solved

By Noether normalization choose a polynomial subring $R=k[t_1,\ldots,t_d]\subseteq A$ with $A$ finite over $R$. Integrality over $A$ and over $R$ is equivalent for elements of $L$ by transitivity. Write $F=\operatorname{Frac}R$. The separable case was proved in the text. In characteristic $p>0$ choose generators $z_1,\ldots,z_s$ of the finite extension $L/F$ and a common $q=p^e$ such that each $z_i^q$ is separable over $F$, by removing the inseparable powers from its minimal polynomial.

Inside an algebraic closure let $F'=k^{1/q}(t_1^{1/q},\ldots,t_d^{1/q})$. Taking coefficientwise $q$th roots of separable polynomial equations for $z_i^q$ gives separable equations for $z_i$ over $F'$. Only finitely many elements of $k^{1/q}$ occur in these coefficients, so a finite extension $k'/k$ inside $k^{1/q}$ suffices for them all. Set $R'=k'[t_1^{1/q},\ldots,t_d^{1/q}]$ and $F_0=\operatorname{Frac}R'$. Then $R'$ is a normal polynomial ring finite over $R$, and $L F_0/F_0$ is finite separable. Its integral closure $B'$ over $R'$ is finite over $R'$ by the separable case, hence finite over $R$. Every element of $L$ integral over $R$ belongs to $B'$. The desired closure is therefore an $R$-submodule of a finite module over Noetherian $R$, hence finite over $R$. The same generators suffice over $A$.
