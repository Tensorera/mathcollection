# Theorem 2.13 (1)–(3)

**Label:** Theorem 2.13 (1)–(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s06-spectral-invariants.tex#L20-L40) · [Functional mixing criteria](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s07-mixing.tex#L273-L303)

Let $W:L^2(m_2)\to L^2(m_1)$ be unitary with $WU_2=U_1W$.

**(1)** The map $W$ carries $\ker(U_2-I)$ bijectively onto $\ker(U_1-I)$. Ergodicity is equivalent to this fixed space having dimension one, since it always contains the constants. Its dimension is preserved.

**(2)** Suppose $T_1$ is weakly mixing. It is ergodic, hence so is $T_2$ by (1). Therefore $W$ maps the constant subspace onto the constant subspace and its orthogonal complement onto the corresponding orthogonal complement. Write $h_0=h-\int h\,dm_2$ and similarly for $k$. Then the centered correlation of $h,k$ at time $n$ equals $\langle U_2^nh_0,k_0\rangle=\langle U_1^nWh_0,Wk_0\rangle$. The latter has vanishing absolute Cesàro mean by Theorem 1.23(ii). The same criterion proves weak mixing of $T_2$.

**(3)** Under strong mixing of $T_1$ both transformations are again ergodic by (1). Use the same identity for centered correlations. The right side now tends to zero in the ordinary sense by Theorem 1.23(iii). Restoring the means proves strong mixing of $T_2$.

Applying the arguments to $W^{-1}$ gives all reverse implications. No invertibility of the underlying point maps is needed.
