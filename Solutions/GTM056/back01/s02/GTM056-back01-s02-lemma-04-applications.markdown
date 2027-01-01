# Applications (a), (b), and (c) of Lemma 2.4

**Label:** Applications (a), (b), and (c) of Lemma 2.4

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch09-s02-a-generalization-of-the-quotient-space-topology.tex#L70)

**Status:** Solved

(a) For successive quotient maps $f:X\to Y$ and $g:Y\to Z$, a set $U\subseteq Z$ is open exactly when $g^{-1}(U)$ is open, equivalently when $(gf)^{-1}(U)$ is open. The composite is onto and therefore quotient.

(b) Identify the iterated disjoint union with the single disjoint union indexed by pairs $(\lambda,\mu)$. A subset is open in the iterated sum precisely when its intersection with each outer summand is open, which in turn is equivalent to openness on every inner summand. This is the topology of the single sum.

(c) Define $f(\varphi_\lambda(x))=\psi_\lambda(f_\lambda(x))$. The disjoint summands cover $X$, so this is well defined and unique. Surjectivity holds summand by summand. For $U\subseteq Y$, openness of $f^{-1}(U)$ is equivalent to openness of every $f_\lambda^{-1}(\psi_\lambda^{-1}(U))$. Since each $f_\lambda$ is quotient, this is equivalent to openness of every $\psi_\lambda^{-1}(U)$, which is exactly openness of $U$ in the topological sum. Thus $f$ is continuous and quotient.
