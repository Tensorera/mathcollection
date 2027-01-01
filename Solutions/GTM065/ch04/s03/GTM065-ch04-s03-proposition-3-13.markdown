# Proposition 3.13

**Label:** Proposition 3.13

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L425) · [Local definition](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L171)

Chapter I, §1, Definition 1.1(a) and the coordinate-system definition following it require open domains and images. Connectedness is unnecessary. In positive dimension any pair of distinct points lies in a common chart. Take disjoint coordinate balls around them and translate their coordinate images to disjoint balls. The combined homeomorphism satisfies the smooth-function criterion by Definition 1.1(b), applied separately on both pieces. Equal points already lie in one chart. In dimension zero compactness gives a finite discrete space, so all the required bounds hold by finite dimensionality.

Cover $X\times X$ by the sets $U\times U$ for these charts. For a compatible metric on compact $X$ take a Lebesgue number for this cover in the maximum product metric. Choose a finite smooth partition of unity $\rho_i$ with supports of smaller diameter, by refining with small balls. For each ordered pair $i,j$ the product of supports lies in some $U\times U$, so both supports lie in $U$. Choose $U'\Subset U$ containing $\operatorname{supp}\rho_j$. Definitions 3.6 and 3.12 now give, in these coordinates,
$$
\rho_i L(\rho_j u)=\rho_i L(p_{ij})(\rho_j u)
$$
with symbol of order $m$. Multiplying the symbol by $\rho_i$ gives uniform compact base support even if one uses $S^m$ in Definition 3.12.

Fix any real $s$. Theorem 3.4 bounds this local output in order $s-m$ by a constant times the local input norm of order $s$. For clarity, the weighted convolution estimate there works for either sign of $r=s-m$ since $\langle\xi\rangle^r/\langle\eta\rangle^r\le 2^{|r|/2}\langle\xi-\eta\rangle^{|r|}$, with $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$, and one takes $2N>n+|r|$ for an integrable kernel.

By §1 independence of Sobolev norms, the local input norm is controlled by the global one (use a partition including $\rho_j$ in this chart, splitting $1-\rho_j$ by another partition). For the output use a partition with one member supported in this chart and identically one near $\operatorname{supp}\rho_i$, so its global norm in that partition equals the local norm. Summing over all pairs yields $\|Lu\|_{s-m}\le C_s\|u\|_s$ since $Lu=\sum_{i,j}\rho_i L(\rho_j u)$. Density gives the unique continuous extension for each $s$, exactly the condition in §2. In particular, maps between distinct components are tested by the combined charts.
