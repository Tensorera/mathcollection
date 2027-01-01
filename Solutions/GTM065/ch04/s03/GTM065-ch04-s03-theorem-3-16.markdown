# Theorem 3.16 — exact symbol sequence (3.15)

**Label:** Theorem 3.16 — exact symbol sequence (3.15)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L466)

The inclusion of $K_m=\ker\sigma_m$ is injective and its image is the kernel by definition. For surjectivity choose a locally finite relatively compact trivializing atlas with subordinate partition $\phi_j$ and cutoffs $\psi_j\in C_c^\infty(U_j)$ equal to one near $\operatorname{supp}\phi_j$. Let $s$ be a prescribed smooth homogeneous degree-$m$ bundle symbol. In each chart put $p_j(x,\xi)=\chi(\xi)\phi_j(x)s(x,\xi)$, where $\chi$ vanishes near zero and equals one for $|\xi|\ge1$. Homogeneity gives the symbol derivative estimates on the unit sphere and hence at all large frequencies. The remaining frequency region is compact, so $p_j\in S_0^m$ with principal symbol $\phi_js$.

Define $Lu=\sum_jL(p_j)(\psi_ju)$ in the local frames, extending outputs by zero. The output supports lie inside $\operatorname{supp}\phi_j$ and the sum is locally finite. Local coordinate change and amplitude reduction give the principal symbol $\sum_j\phi_j s\psi_j=s$ in the localized pseudodifferential calculus.

For vanishing principal symbol, the remainder requirement of Definition 3.1 gives local symbols in $\tilde S^{m-1}$. On compact $X$, the local Sobolev estimates of Theorem 3.4, patched as in Proposition 3.13 with the usual smooth off-diagonal kernel condition, imply $L\in\mathrm{OP}_{m-1}$. This proves the stated kernel estimate.

Lines 472–478 insert $\phi_j$ into both the symbol and the input. That prescription generally gives $\sum_j\phi_j^2s$. The construction above uses the partition once and a cutoff equal to one for the other factor. The proof also uses the usual localized interpretation of Definitions 3.6–3.7, including control of off-diagonal action as discussed for Proposition 3.13.
