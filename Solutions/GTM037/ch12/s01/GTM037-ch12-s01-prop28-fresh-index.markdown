# Proposition 12.28 — Changing one auxiliary coordinate (3)

**Label:** Proposition 12.28 (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L451)

**Status:** Solved

Use $S_{ij}=s_j^i$. Suppose the temporary coordinate $k_u$ is to be replaced by the fresh coordinate $l$. Let $b$ be the result of moving every original coordinate other than $u$ to its designated temporary coordinate. Since the initial support lies below $m$ and the temporary indices are distinct and fresh, 12.8(vii) gives $c_{k_u}b=c_l b=b$.

By 12.6(x), the substitutions within the first block commute with one another, as do those within the second block. Move $S_{u k_u}$ to the outside of the first block and $S_{k_u j_u}$ to the inside of the second block. The part of the expression between the remaining substitutions is then

$$S_{k_u j_u}S_{u k_u}b=S_{k_u j_u}S_{u k_u}c_{k_u}c_l b=S_{l j_u}S_{u l}c_{k_u}c_l b=S_{l j_u}S_{u l}b.$$

The middle equality is 12.6(xiii). The remaining substitutions have not changed. Restoring their original order yields exactly the expression with $l$ substituted for $k_u$ in both blocks. This proves (3) even when target argument indices coincide.
