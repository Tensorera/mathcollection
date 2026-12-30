# GTM176 · Problem 2-11

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**Uniqueness.** Let $\langle\cdot,\cdot\rangle$ be a fiber metric with (2.15). Let $(E_i)$ be a local orthonormal frame with coframe $(\varepsilon^j)$. The tensors $E_{i_1}\otimes\dots\otimes E_{i_k}\otimes\varepsilon^{j_1}\otimes\dots\otimes\varepsilon^{j_l}$ form a frame of $T^{(k,l)}TM$. By (2.15) and the orthonormality of $(E_i)$, $(\varepsilon^j)$, they are orthonormal. So the fiber metric is determined, and the tensor products of an orthonormal frame form an orthonormal frame.

**Existence.** Define a fiber metric in terms of an arbitrary local frame, with $g_{ij}$, $g^{ij}$ the metric components, by

```math
\langle F,G\rangle=g_{i_1r_1}\cdots g_{i_kr_k}\,g^{j_1s_1}\cdots g^{j_ls_l}\,F^{i_1\dots i_k}_{j_1\dots j_l}\,G^{r_1\dots r_k}_{s_1\dots s_l}.\qquad(*)
```

The right side is a complete contraction of the tensor $G$ with $F$ after lowering and raising all its indices (namely of $F\otimes G\otimes g\otimes\dots\otimes g^{\sharp\sharp}\dots$), so it does not depend on the frame, and it is a smooth function for smooth $F$, $G$. It is bilinear and symmetric. In an orthonormal frame it is $\sum F^{i_1\dots}_ {j_1\dots}G^{i_1\dots}_ {j_1\dots}$, so it is positive definite.

*Property (2.15):* if $F=\alpha_1\otimes\dots\otimes\alpha_{k+l}$, $G=\beta_1\otimes\dots\otimes\beta_{k+l}$, the components are products, and $(\ast )$ splits into the product of the factors $g_{ir}\alpha^i\beta^r=\langle\alpha,\beta\rangle$ for vectors and $g^{js}\alpha_j\beta_s=\langle\alpha,\beta\rangle$ for covectors. $\blacksquare$
