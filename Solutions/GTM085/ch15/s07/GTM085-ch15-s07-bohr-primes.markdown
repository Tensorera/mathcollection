# 15.7.12 (Bohr inequality for primes)

**Label:** 15.7.12 (Bohr inequality for primes)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s07-dual-aspects-helson-sets.tex#L127-L138)

Let $p_1,\ldots,p_m$ be all primes dividing integers in the finite support of $\phi$, and write $n=\prod p_j^{a_j(n)}$. Put $P(z)=\sum_n\phi(n)\prod z_j^{a_j(n)}$. Unique factorization implies that the logarithms of the $p_j$ are rationally independent. The continuous one-parameter subgroup $(p_1^{-it},\ldots,p_m^{-it})$ is therefore dense in the torus by Kronecker's theorem, since its only annihilating integer tuple is zero. Thus the supremum on the right of (15.7.6) equals $\|P\|_{C(T^m)}$.

The homogeneous degree-one component is $P_1(z)=\sum_j\phi(p_j)z_j$. It satisfies $P_1(z)=\int_0^{2\pi}P(e^{i\theta}z)e^{-i\theta}\,d\theta/(2\pi)$ and hence $\|P_1\|_\infty\leq\|P\|_\infty$. Choosing the coordinate phases independently to cancel those of $\phi(p_j)$ gives $\|P_1\|_\infty=\sum_{p\text{ prime}}|\phi(p)|$. This proves (15.7.6) with $B=1$, which is optimal by a single prime term. Constant-only support gives a zero left side.
