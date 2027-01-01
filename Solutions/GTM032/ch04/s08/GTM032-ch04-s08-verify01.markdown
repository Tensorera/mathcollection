# Chapter IV, §8, Theorem 19 — Reduction of closure under multiplication

**Label:** Chapter IV, §8, Theorem 19, verification of closure under multiplication

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex09-exercises.tex#L89) · [Ordered monomials (25)](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex09-exercises.tex#L84)

**Status:** Solved

Let $A$ be the right $P$-span of the ordered monomials $M_k=D_1^{k_1}\cdots D_m^{k_m}$ with $0\le k_i<p$. Suppose $(M_kR_\rho)D_j\in A$ for every permitted $k$, every scalar $\rho$ and every $j$. By distributivity of composition over finite sums, this implies $TD_j\in A$ for every $T\in A$.

Induction on the length of a word now gives $TD_{j_1}\cdots D_{j_l}\in A$ for every word, including the empty word. In particular $TM_l\in A$ for each ordered monomial $M_l$. Right scalar multiplication preserves $A$ by construction, so $T(M_lR_\sigma)\in A$. Summing over an arbitrary presentation of the second factor gives $TU\in A$ for all $T,U\in A$. The monomial with all exponents zero is the identity. Thus the single-generator closure tests suffice for the unital subring property used in the proof.
