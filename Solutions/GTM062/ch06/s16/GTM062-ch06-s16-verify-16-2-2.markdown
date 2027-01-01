# 16.2.2. Theorem.

**Label:** 16.2.2. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L28)

**Status:** Solved

Set $Z_i=\zeta_iG$, $H_0=H$ and $H_{i+1}=N_G(H_i)$. Each $H_i$ is normal in $H_{i+1}$ by definition. We prove $Z_i\le H_i$ by induction. The base case is $Z_0=1\le H$.

Assume $Z_i\le H_i$. For $z\in Z_{i+1}$ and $h\in H_i$, we have $[h,z]\in Z_i\le H_i$, so $z^{-1}hz=h[h,z]\in H_i$. The same statement for $z^{-1}$ gives equality of the conjugate subgroup with $H_i$. Thus $z\in N_G(H_i)$ and $Z_{i+1}\le H_{i+1}$.

If the class is $c$, then $G=Z_c\le H_c\le G$, whence $H_c=G$. The resulting normalizer chain is a subnormal series of length at most $c$.
