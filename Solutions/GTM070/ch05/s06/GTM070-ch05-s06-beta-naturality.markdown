# Theorem 6.2. Naturality of β

**Label:** Theorem 6.2. Naturality of β

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s06-the-universal-coefficient-theorem.tex#L110-L149)

Take a free presentation $0\to F_1\xrightarrow hF_0\to G\to0$. Set $T=H_{n-1}(K)$ and identify $\operatorname{Tor}(T,G)$ with $\ker(T\otimes F_1\to T\otimes F_0)$, writing $j$ for its inclusion. The construction in the proof characterizes $\beta$ by $\alpha_{F_1}j\beta=\beta_0$, where $\beta_0$ is the presentation Bockstein. Here $j$ is injective and $\alpha_{F_1}$ is an isomorphism.

For a chain map $f:K\to L$ of free complexes, the presentation gives a commuting morphism of tensorized short exact sequences. Naturality of their connecting maps, together with naturality of $\alpha_{F_1}$, gives $\beta_L(f\otimes1)_*=\operatorname{Tor}(f_*,1)\beta_K$ after canceling the injective composite in the target.

For a coefficient map $u:G\to G'$ choose free presentations of both groups. Lift the composite $F_0\to G\to G'$ to $u_0:F_0\to F'_0$ using freeness. Its restriction to the kernel uniquely defines $u_1:F_1\to F'_1$. The resulting presentation ladder induces the same commutative connecting-map diagram, now with $1\otimes u_i$ on the free terms. Restriction of $1\otimes u_1$ to the indicated kernels is $\operatorname{Tor}(1,u)$. Indeed two lifts differ on $F_0$ by $h'D$ for some $D:F_0\to F'_1$, so their maps on $F_1$ differ by $Dh$, zero on the tensor kernel. Canceling the target composite proves $\beta_{G'}(1\otimes u)_*=\operatorname{Tor}(1,u)\beta_G$. This also shows independence of presentation via comparison of two presentations of the same group.
